import streamlit as st
from predict import predict_disease

def set_custom_style():
    st.markdown(
        """
        <style>
        /* Main background gradient */
        .stApp {
            background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            color: white;
        }
        
        /* Custom card styling */
        .prediction-card {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 25px;
            margin: 15px 0;
            border: 1px solid rgba(255, 255, 255, 0.2);
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        }
        
        /* Model result cards */
        .model-result {
            background: linear-gradient(135deg, rgba(76, 161, 175, 0.3), rgba(44, 83, 100, 0.3));
            border-left: 4px solid #4ca1af;
            padding: 15px 20px;
            margin: 10px 0;
            border-radius: 10px;
            transition: transform 0.2s;
        }
        
        .model-result:hover {
            transform: translateX(5px);
        }
        
        /* Final prediction styling */
        .final-prediction {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 15px;
            padding: 30px;
            text-align: center;
            box-shadow: 0 10px 40px rgba(102, 126, 234, 0.4);
            margin: 20px 0;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% {
                box-shadow: 0 10px 40px rgba(102, 126, 234, 0.4);
            }
            50% {
                box-shadow: 0 10px 60px rgba(102, 126, 234, 0.6);
            }
        }
        
        /* Title styling */
        .main-title {
            text-align: center;
            font-size: 3rem;
            font-weight: bold;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 10px;
        }
        
        .subtitle {
            text-align: center;
            font-size: 1.1rem;
            color: rgba(255, 255, 255, 0.8);
            margin-bottom: 30px;
        }
        
        /* Input styling */
        .stTextInput input {
            background: rgba(255, 255, 255, 0.1);
            border: 2px solid rgba(255, 255, 255, 0.3);
            border-radius: 10px;
            color: white;
            font-size: 1.1rem;
            padding: 15px;
        }
        
        .stTextInput input:focus {
            border-color: #667eea;
            box-shadow: 0 0 15px rgba(102, 126, 234, 0.5);
        }
        
        /* Button styling */
        .stButton button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 15px 40px;
            font-size: 1.1rem;
            font-weight: bold;
            width: 100%;
            transition: all 0.3s;
            box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
        }
        
        .stButton button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 30px rgba(102, 126, 234, 0.6);
        }
        
        /* Info box */
        .info-box {
            background: rgba(102, 126, 234, 0.2);
            border-left: 4px solid #667eea;
            padding: 15px;
            border-radius: 8px;
            margin: 20px 0;
        }
        
        /* Divider */
        hr {
            border: none;
            height: 2px;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
            margin: 30px 0;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# Page configuration
st.set_page_config(
    page_title="AI Disease Prediction System",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Apply custom styling
set_custom_style()

# Header
st.markdown('<h1 class="main-title">🩺 AI Disease Prediction</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtitle">Advanced machine learning models to predict diseases based on symptoms</p>',
    unsafe_allow_html=True
)

# Info box
st.markdown(
    """
    <div class="info-box">
        💡 <strong>How it works:</strong> Enter your symptoms separated by commas, and our AI models will analyze them to predict potential diseases.
    </div>
    """,
    unsafe_allow_html=True
)

# Input section
st.markdown("### 📝 Enter Your Symptoms")
symptoms = st.text_input(
    "Symptoms",
    placeholder="e.g. skin_rash, fever, headache, fatigue",
    label_visibility="collapsed"
)

st.markdown("<br>", unsafe_allow_html=True)

# Predict button
if st.button("🔍 Analyze Symptoms"):
    if symptoms.strip() == "":
        st.warning("⚠️ Please enter at least one symptom to continue.")
    else:
        with st.spinner("🧠 Analyzing symptoms with AI models..."):
            result = predict_disease(symptoms)
        
        st.success("✅ Analysis Complete!")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Model predictions
        st.markdown("### 🤖 Model Predictions")
        
        models = ["Random Forest", "Naive Bayes", "SVM"]
        icons = ["🌲", "📊", "⚡"]
        
        for icon, model in zip(icons, models):
            st.markdown(
                f"""
                <div class="model-result">
                    <strong>{icon} {model}:</strong> <span style="color: #4ca1af; font-size: 1.1rem;">{result[model]}</span>
                </div>
                """,
                unsafe_allow_html=True
            )
        
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # Final prediction
        st.markdown(
            f"""
            <div class="final-prediction">
                <h2 style="margin: 0; color: white;">🎯 Final Diagnosis</h2>
                <h1 style="margin: 15px 0; color: white; font-size: 2.5rem;">{result['Final Prediction']}</h1>
                <p style="margin: 0; color: rgba(255, 255, 255, 0.9); font-size: 0.9rem;">
                    ⚕️ Please consult a healthcare professional for proper diagnosis
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    """
    <div style="text-align: center; color: rgba(255, 255, 255, 0.5); font-size: 0.9rem;">
        <p>⚠️ This is an AI-powered prediction tool and should not replace professional medical advice.</p>
    </div>
    """,
    unsafe_allow_html=True
)