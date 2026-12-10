import knime.scripting.io as knio
import math
import pandas as pd

# 1. Recuperar a magnitude vinda do input do KNIME de forma segura
input_df = knio.input_tables[0].to_pandas()

# Forçar os nomes das colunas a não terem espaços nas pontas e verificar conteúdo
if input_df is not None and not input_df.empty:
    # Limpa possíveis espaços nos nomes das colunas (ex: "Absolute Magnitude " -> "Absolute Magnitude")
    input_df.columns = input_df.columns.str.strip()
    
    if "Absolute_Magnitude" in input_df.columns:
        # Extrai o valor e garante que o Python o lê como um número decimal (float)
        h = float(input_df["Absolute_Magnitude"].iloc[0])
        print(f"A usar valor dinâmico do KNIME: {h}")
    else:
        h = 21.6
        print(f"Coluna 'Absolute Magnitude' não encontrada. Colunas disponíveis: {list(input_df.columns)}. A usar padrão: {h}")
else:
    h = 21.6  # Valor padrão para testes locais
    print(f"Tabela de input vazia ou nula. A usar valor padrão: {h}")
    
# 2. Constantes Físicas (Modelagem Padrão)
albedo = 0.15          # Albedo médio para asteroides rochosos
densidade = 2500       # Densidade média em kg/m^3
v_sonda = 15000        # Velocidade de impacto da sonda (15 km/s)
delta_v_necessario = 0.02 # Delta-V para desviar o asteroide em m/s

# 3. Equações Astrofísicas
d_km = (1328 / math.sqrt(albedo)) * (10 ** (-0.2 * h))
d_m = d_km * 1000

raio = d_m / 2
volume = (4/3) * math.pi * (raio ** 3)
massa_kg = volume * densidade

massa_sonda_kg = (massa_kg * delta_v_necessario) / v_sonda
massa_sonda_ton = massa_sonda_kg / 1000

# 4. Criar a Tabela de Saída limpa para o KNIME
resultados = {
    "Diametro_Estimado_Metros": [round(d_m, 1)],
    "Massa_Asteroide_Toneladas": [round(massa_kg / 1000, 0)],
    "Massa_Sonda_Necessaria_Toneladas": [round(massa_sonda_ton, 2)]
}

knio.output_tables[0] = knio.Table.from_pandas(pd.DataFrame(resultados))
