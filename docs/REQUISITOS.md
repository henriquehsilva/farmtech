# 📄 Documento de Requisitos – FarmTech Solutions

## 🌱 Contexto
A FarmTech Solutions fechou contrato com uma fazenda que deseja **migrar para Agricultura Digital**, utilizando **inovação tecnológica** para aumentar a produtividade e eficiência.  
O objetivo desta fase inicial é definir as **culturas agrícolas** que serão contempladas, suas **representações geométricas** para cálculo de área e os **requisitos funcionais** da aplicação em Python.  

---

## 🌾 Culturas Selecionadas
Após pesquisa sobre as culturas predominantes no estado, foram escolhidas:  

1. **Soja** 🌱  
   - Principal cultura agrícola do estado.  
   - Forte relevância econômica, com ampla área de plantio.  
   - **Figura geométrica associada:** **Retângulo** → pela característica de plantios regulares em grandes talhões.  

2. **Milho** 🌽  
   - Cultura de rotação comum junto à soja, complementando a produtividade anual.  
   - Relevância para mercado interno (alimentação animal) e externo (exportação).  
   - **Figura geométrica associada:** **Círculo** → representando áreas de plantio sob pivô central de irrigação.  

---

## 📐 Figuras Geométricas para Cálculo de Área
- **Retângulo**: `Área = base × altura`  
- **Círculo**: `Área = π × raio²`  

Essas fórmulas serão utilizadas para calcular a área disponível para cada cultura e, posteriormente, o consumo de insumos.  

---

## 📝 Requisitos Funcionais da Aplicação (Python)
1. **Entrada de dados**  
   - Inserir dados da área de plantio (medidas da figura geométrica).  
   - Inserir dados de insumos (tipo de produto, quantidade por metro ou hectare).  

2. **Cálculo da área**  
   - Processar os dados de acordo com a figura geométrica associada.  

3. **Cálculo de insumos**  
   - Determinar a quantidade total necessária para o plantio/manejo.  

4. **Saída de dados**  
   - Exibir resultados no terminal de forma clara e organizada.  

5. **Gerenciamento dos dados (CRUD em vetores)**  
   - Criar, ler, atualizar e excluir dados armazenados em vetores.  

6. **Menu interativo**  
   - Disponibilizar opções para o usuário navegar entre funcionalidades.  

7. **Rotinas de controle**  
   - Estruturas de decisão (`if/else`) e repetição (`while/for`) implementadas no código.  

---

## 📊 Requisitos Funcionais da Aplicação (R)
1. Importar os dados processados no Python.  
2. Calcular **estatísticas básicas**: média e desvio padrão.  
3. **(Extra)** Conectar-se a uma **API meteorológica pública** para:  
   - Obter informações climáticas.  
   - Processar dados e exibir no terminal.  

---

## 📚 Requisito de Formação Social
- Resumir o artigo da **Embrapa**:  
  👉 [Capítulo 8 – Agricultura Digital e Sustentabilidade](https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1003485/1/CAP8.pdf)  
- Entrega em até **1 página A4**, fonte **Arial 11**, espaçamento **1**, margens de **2 cm**.  

---

## 🚀 Próximos Passos
- Implementar protótipo em **Python** para entrada e cálculo das áreas.  
- Criar módulo em **R** para análises estatísticas.  
- Integrar tudo em repositório GitHub colaborativo.  
- Preparar vídeo de demonstração para entrega final.  

---

👨‍💻 **Equipe:** FarmTech Solutions  
📅 **Fase:** 1 – Definição de Culturas e Requisitos Iniciais
