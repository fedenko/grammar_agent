import streamlit as st
import requests

# FastAPI backend URL
API_URL = "http://app:8000"

# Configure page for wider layout
st.set_page_config(
    page_title="GenAI Grammar Agent",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better spacing
st.markdown("""
<style>
    .stMarkdown {
        max-width: none;
    }
    .main .block-container {
        max-width: 1200px;
        padding-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

st.title("GenAI Grammar Agent")
st.markdown("**Перекладач + Пояснення граматики** на основі spaCy")

# Example prompts
st.subheader("Спробуйте ці приклади:")
examples = [
    "Переклади 'She had given him a gift' українською та поясніть граматику",
    "Поясни граматику речення: 'I have been studying English for 3 years'",
    "У чому різниця між past perfect та present perfect?",
    "Проаналізуй граматичну структуру: 'The quick brown fox jumps over the lazy dog'"
]

selected_example = st.selectbox("Оберіть приклад або введіть власний:", ["Власний запит"] + examples)

if selected_example != "Власний запит":
    user_input = st.text_area("Ваше питання:", value=selected_example, height=100)
else:
    user_input = st.text_area("Ваше питання:", height=100)

# Action buttons
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    send_button = st.button("Відправити", type="primary", use_container_width=True)

with col2:
    clear_button = st.button("Очистити", use_container_width=True)

with col3:
    st.empty()  # Spacer

# Handle button actions and display responses in full width
if send_button:
    if user_input.strip():
        with st.spinner("Агент думає..."):
            try:
                response = requests.post(
                    f"{API_URL}/query",
                    json={"question": user_input},
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    st.success("Відповідь агента:")
                    # Full width response area - no columns, just like the question area
                    st.markdown("---")
                    answer = result.get("answer", "Відповідь не надано")
                    # Display in expandable section if response is long
                    if len(answer) > 500:
                        with st.expander("Повна відповідь", expanded=True):
                            st.markdown(answer)
                    else:
                        st.markdown(answer)
                else:
                    st.error(f"Помилка: {response.status_code}")
            
            except requests.exceptions.RequestException as e:
                st.error(f"Помилка з'єднання: {str(e)}")
                st.info("Переконайтеся, що backend працює")
    else:
        st.warning("Будь ласка, введіть питання")

if clear_button:
    st.rerun()

# Health check
st.subheader("Стан системи")
try:
    health = requests.get(f"{API_URL}/health", timeout=5)
    if health.status_code == 200:
        health_data = health.json()
        if health_data.get("agent_ready"):
            st.success("Агент готовий")
        else:
            st.warning("Агент запускається...")
    else:
        st.error("Backend не відповідає")
except:
    st.error("Неможливо підключитися до backend")

# About section
with st.expander("Про цього агента"):
    st.markdown("""
    **Технологічний стек:**
    - LangChain фреймворк для агентів
    - OpenRouter API з багатьма моделями
    - spaCy для граматичного аналізу  
    - FastAPI backend
    - Streamlit frontend
    
    **Можливості:**
    - Переклад між англійською/українською
    - Детальний граматичний аналіз з spaCy
    - Освітні пояснення
    """)
