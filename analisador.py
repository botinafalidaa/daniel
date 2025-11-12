# Autor: Daniel
# Mini Analisador de Texto

def analisar_texto(texto):
    print("\n=== ANÁLISE SIMPLES DE TEXTO ===")
    print(f"Entrada: \"{texto}\"")
    palavras = texto.split()
    print(f"Palavras: {len(palavras)} | Caracteres (sem espaços): {len(texto.replace(' ', ''))}\n")
    
    print("--- CARACTERES ---")
    for i, c in enumerate(texto):
        if c.isspace(): continue
        tipo = "Letra" if c.isalpha() else "Número" if c.isdigit() else "Símbolo"
        print(f"[{i}] '{c}' → {tipo} | ASCII: {ord(c)} | Hex: {hex(ord(c))}")
    
    print("\n--- PALAVRAS ---")
    for i, p in enumerate(palavras, 1):
        hexa = ' '.join(hex(ord(c)) for c in p)
        print(f"{i}. \"{p}\" → Tam: {len(p)} | Hex: {hexa}")

if _name_ == "_main_":
    texto = input("Digite uma frase: ")
    analisar_texto(texto)