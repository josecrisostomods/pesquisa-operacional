import streamlit as st
import pulp

# Configuração da página web
st.set_page_config(page_title="Otimização de Pizzaria", page_icon="🍕")

st.title("🍕 Otimizador de Produção de Pizzas")
st.write("Insira os dados do seu estoque e o lucro desejado para descobrir a produção ideal!")

# --- SEÇÃO 1: Entrada de Dados (Interface Web) ---
st.header("📦 Estoque Disponível (kg)")
col1, col2, col3, col4 = st.columns(4)
with col1:
    estoque_massa = st.number_input("Massa", min_value=0.0, value=10.0, step=0.5)
with col2:
    estoque_queijo = st.number_input("Queijo", min_value=0.0, value=5.0, step=0.5)
with col3:
    estoque_molho = st.number_input("Molho", min_value=0.0, value=4.0, step=0.5)
with col4:
    estoque_calabresa = st.number_input("Calabresa", min_value=0.0, value=2.0, step=0.5)

st.header("💰 Lucro por Pizza (R$)")
col_lucro1, col_lucro2 = st.columns(2)
with col_lucro1:
    lucro_mucarela = st.number_input("Lucro Muçarela", min_value=0.0, value=20.0, step=1.0)
with col_lucro2:
    lucro_calabresa = st.number_input("Lucro Calabresa", min_value=0.0, value=25.0, step=1.0)

st.divider()

# --- SEÇÃO 2: Processamento e Otimização ---
if st.button("Calcular Produção Máxima", type="primary"):
    
    # Criar o problema
    prob = pulp.LpProblem("Otimizacao_Pizzas", pulp.LpMaximize)

    # Variáveis de decisão (inteiros)
    x1 = pulp.LpVariable("pizza_mucarela", lowBound=0, cat='Integer')
    x2 = pulp.LpVariable("pizza_calabresa", lowBound=0, cat='Integer')

    # Função objetivo (usa os dados digitados na web)
    prob += lucro_mucarela * x1 + lucro_calabresa * x2, "Lucro_Total"

    # Restrições (usa os dados digitados na web)
    prob += 0.5 * x1 + 0.5 * x2 <= estoque_massa, "Massa"
    prob += 0.3 * x1 + 0.2 * x2 <= estoque_queijo, "Queijo"
    prob += 0.2 * x1 + 0.2 * x2 <= estoque_molho, "Molho"
    prob += 0.15 * x2 <= estoque_calabresa, "Calabresa"

    # Resolver
    prob.solve(pulp.PULP_CBC_CMD(msg=0))

    # --- SEÇÃO 3: Exibição dos Resultados ---
    if pulp.LpStatus[prob.status] == "Optimal":
        st.success("Cálculo realizado com sucesso! Aqui está a recomendação:")
        
        col_res1, col_res2, col_res3 = st.columns(3)
        col_res1.metric("Pizzas de Muçarela", int(x1.varValue))
        col_res2.metric("Pizzas de Calabresa", int(x2.varValue))
        col_res3.metric("Lucro Máximo Estimado", f"R$ {pulp.value(prob.objective):.2f}")
    else:
        st.error("Não foi possível encontrar uma solução ótima com esses dados.")