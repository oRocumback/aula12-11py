import requests
import pandas as pd
import matplotlib.pyplot as plt


print("Passo 1: A chamar a API 'JSONPlaceholder'...")


url_da_api = "https://jsonplaceholder.typicode.com/todos"

try:

    resposta = requests.get(url_da_api)

    resposta.raise_for_status() 
    
    print("Sucesso! A API respondeu com o código 200 (OK).")

except requests.exceptions.RequestException as e:
    print(f"Erro ao chamar a API: {e}")
    exit()


print("\nA processar a resposta JSON...")
dados_em_lista = resposta.json()
print("\nTransformar a Lista em DataFrame...")

df_tarefas = pd.DataFrame(dados_em_lista)

print("Dados carregados e transformados em DataFrame:")
print(df_tarefas.head()) 
print("\n" + "="*40 + "\n")


completed = df_tarefas[df_tarefas["completed"]].groupby("userId").size()

plt.figure(figsize=(10, 6))
completed.plot(kind="bar")
plt.xlabel("userId")
plt.ylabel("Completed contagem")
plt.title("tarefas completas por usuário")
plt.tight_layout()
plt.show()

print(dados_em_lista)