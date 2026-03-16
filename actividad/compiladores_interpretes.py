import re

TOKEN_TYPES = [
    # Palabras clave como en un lenguaje de programacion tipico 
    ('PALABRA_CLAVE', r'\b(if|else|while|return|function|for|break|continue)\b'),
    
    # Tipos especiales 
    ('BOOLEANO', r'\b(true|false)\b'),
    ('NULO', r'\b(null)\b'),
    
    # NÚMEROS AVANZADOS acepta enteros, flotantes, notación científica y números hexadecimales, binarios y octales
    ('NUMERO', r'\b-?(0[xX][0-9a-fA-F]+|0[bB][01]+|0[oO][0-7]+|\d+(\.\d+)?([eE][-+]?\d+)?)\b'),
    
    # Operadores 
    ('OPERADOR_INCREMENTO', r'\+\+|--'),
    ('OPERADOR_COMPARACION', r'==|!=|<=|>='),
    ('OPERADOR_LOGICO', r'&&|\|\|'),
    ('OPERADOR', r'[+\-*/=<>!]'),
    
    # Símbolos
    ('CORCHETES', r'[\[\]]'),
    ('SIMBOLO', r'[(),{};]'),
    ('DOS_PUNTOS', r':'),
    ('PUNTO', r'\.'),
    
    # Cadenas
    ('CADENA', r'"[^"]*"|\'[^\']*\''),
    
    # Comentarios 
    ('COMENTARIO_MULTILINEA', r'/\*.*?\*/'),
    ('COMENTARIO', r'//.*'),
    
    # Identificadores
    ('IDENTIFICADOR', r'\b[a-zA-Z_]\w*\b'),
    
    # Espacios en blanco y saltos de línea (no los guardo como tokens)
    ('ESPACIO_BLANCO', r'\s+'),
]

class Token:
    def __init__(self, type_, value, line, column):
        self.type = type_
        self.value = value
        self.line = line
        self.column = column

    def __repr__(self):
        return f'Token(tipo={self.type}, valor={self.value}, linea={self.line}, columna={self.column})'

def lexer(codigo_fuente):
    tokens = []
    linea = 1
    columna = 1
    posicion = 0

    while posicion < len(codigo_fuente):
        match = None

        for token_type, regex in TOKEN_TYPES:
            regex_match = re.match(regex, codigo_fuente[posicion:], re.DOTALL)
            
            if regex_match:
                match = regex_match.group(0)

                # Manejo especial de espacios en blanco
                if token_type == 'ESPACIO_BLANCO':
                    linea += match.count('\n')
                    if '\n' in match:
                        columna = 1
                    else:
                        columna += len(match)
                    posicion += len(match)
                    break

                # Guardar todos los demás como tokens (incluyendo comentarios)
                tokens.append(Token(token_type, match, linea, columna))

                linea += match.count('\n')
                if '\n' in match:
                    columna = len(match.split('\n')[-1]) + 1
                else:
                    columna += len(match)

                posicion += len(match)
                break

        if not match:
            raise SyntaxError(f'Caracter inesperado "{codigo_fuente[posicion]}" en línea {linea}, columna {columna}')
    
    return tokens

source_code = '''
function add(x,y) {
    return x + y;
}

/* Comentario
   multilinea */

x = -10;
y = 3.14;
z = 1e10;
a = 0xFF;
b = 0b1010;
c = 0o755;

// comentario simple
if (x >= 10 && true) {
    y++;
}
'''

try:
    tokens = lexer(source_code)
    for token in tokens:
        print(token)
except SyntaxError as e:
    print(f"Error de sintaxis: {e}")