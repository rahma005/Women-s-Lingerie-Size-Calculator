import streamlit as st

# --- Page Configuration ---
st.set_page_config(
    page_title="Douce Linge DZ",
    page_icon="🌿",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --- Initialize Session State (Fixes AttributeError) ---
if 'view' not in st.session_state: st.session_state.view = 'landing'
if 'mode' not in st.session_state: st.session_state.mode = None
if 'step' not in st.session_state: st.session_state.step = 1
if 'lang' not in st.session_state: st.session_state.lang = 'Français'

# Measurement initializations
if 'val_waist' not in st.session_state: st.session_state.val_waist = 75
if 'val_hip' not in st.session_state: st.session_state.val_hip = 95
if 'val_underbust' not in st.session_state: st.session_state.val_underbust = 80
if 'val_bust' not in st.session_state: st.session_state.val_bust = 95

# --- Fixed-Height CSS for Mobile ---
def apply_mobile_styles(direction='ltr'):
    st.markdown(f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Inter:wght@400;500;700&family=Noto+Sans+Arabic:wght@400;700&display=swap');

        /* Hide Streamlit UI elements */
        [data-testid="stSidebar"], [data-testid="stSidebarNav"] {{
            display: none !important;
            width: 0px !important;
        }}
        [data-testid="stHeader"], header {{ display: none !important; }}
        #MainMenu, footer {{ visibility: hidden !important; }}
        
        [data-testid="stAppViewBlockContainer"] {{
            padding-top: 2rem !important;
            max-width: 500px !important;
        }}

        .stApp {{
            background-color: #FCF8F2;
            color: #704224;
            direction: {direction};
            font-family: 'Inter', 'Noto Sans Arabic', sans-serif !important;
        }}

        h1, h3 {{
            font-family: 'Playfair Display', 'Noto Sans Arabic', serif !important;
            color: #704224 !important;
            text-align: center !important;
        }}
        
        h1 {{ font-size: 1.8rem !important; margin-bottom: 20px !important; }}
        h3 {{ font-size: 1.4rem !important; }}

        .stMarkdown p {{
            font-family: 'Inter', 'Noto Sans Arabic', sans-serif !important;
            color: #704224 !important;
            opacity: 0.8;
            text-align: center !important;
        }}

        /* STANDARDIZED BUTTON SIZING */
        .stButton>button {{
            background-color: #704224 !important;
            color: #FCF8F2 !important;
            border-radius: 18px !important;
            border: none !important;
            height: 65px !important; 
            min-height: 65px !important;
            max-height: 65px !important;
            width: 100% !important;
            font-weight: 700 !important;
            font-size: 1rem !important;
            margin-top: 10px !important;
            box-shadow: 0 6px 15px rgba(112, 66, 36, 0.1) !important;
            text-transform: uppercase;
            letter-spacing: 1px;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
        }}

        .value-display {{
            background-color: #ffffff;
            padding: 1.5rem 1rem;
            border-radius: 30px;
            border: 1px solid #E8DED2;
            text-align: center;
            margin: 1.2rem 0;
            box-shadow: 0 10px 20px rgba(112, 66, 36, 0.03);
        }}
    </style>
    """, unsafe_allow_html=True)

# --- Translations ---
translations = {
    "English": {
        "dir": "ltr",
        "title": "DOUCE LINGE DZ",
        "welcome": "Find Your Fit",
        "desc": "Professional size calculation tool.",
        "panty": "Panty Size",
        "bra": "Bra Size",
        "waist": "Natural Waist",
        "waist_info": "Measure at the narrowest point.",
        "hip": "Full Hips",
        "hip_info": "Measure at the widest part.",
        "underbust": "Underbust",
        "underbust_info": "Directly under the breasts.",
        "bust": "Full Bust",
        "bust_info": "Widest part of the chest.",
        "calculate": "Get My Size",
        "next": "Continue",
        "back": "Back",
        "restart": "Start Over",
        "result_title": "Your Perfect Fit",
        "cm": "cm"
    },
    "Français": {
        "dir": "ltr",
        "title": "DOUCE LINGE DZ",
        "welcome": "Trouvez Votre Taille",
        "desc": "Calcul professionnel pour notre collection.",
        "panty": "Taille Culotte",
        "bra": "Taille Soutien-gorge",
        "waist": "Taille Naturelle",
        "waist_info": "Mesurez au point le plus étroit.",
        "hip": "Hanches",
        "hip_info": "Mesurez à l'endroit le plus large.",
        "underbust": "Sous-poitrine",
        "underbust_info": "Juste sous la poitrine.",
        "bust": "Tour de Poitrine",
        "bust_info": "L'endroit le plus fort.",
        "calculate": "Calculer la taille",
        "next": "Suivant",
        "back": "Retour",
        "restart": "Recommencer",
        "result_title": "Votre Taille Idéale",
        "cm": "cm"
    },
    "العربية": {
        "dir": "rtl",
        "title": "DOUCE LINGE DZ",
        "welcome": "اكتشفي مقاسك المثالي",
        "desc": "حساب المقاسات باحترافية لمجموعتنا.",
        "panty": "مقاس السروال",
        "bra": "مقاس الصدرية",
        "waist": "محيط الخصر",
        "waist_info": "قيسي أنحف منطقة في الخصر.",
        "hip": "محيط الأرداف",
        "hip_info": "قيسي أعرض منطقة في الأرداف.",
        "underbust": "تحت الصدر",
        "underbust_info": "قيسي تحت الصدر مباشرة.",
        "bust": "محيط الصدر",
        "bust_info": "قيسي أعرض منطقة من الصدر.",
        "calculate": "عرض المقاس النهائي",
        "next": "متابعة",
        "back": "رجوع",
        "restart": "البدء من جديد",
        "result_title": "مقاسك المثالي هو",
        "cm": "سم"
    }
}

# --- Sizing ---
def get_panty_size(hip):
    if hip < 88: return "34 (XS)"
    elif hip < 92: return "36 (S)"
    elif hip < 96: return "38 (M)"
    elif hip < 100: return "40 (L)"
    elif hip < 105: return "42 (XL)"
    else: return "44 (2XL)"

def get_bra_size(u, b):
    diff = b - u
    band = 85 if u < 72 else 90 if u < 77 else 95 if u < 82 else 100
    cup = 'A' if diff < 13 else 'B' if diff < 15 else 'C' if diff < 17 else 'D'
    return f"{band}{cup}"

def main():
    # Language Selection
    langs = list(translations.keys())
    st.session_state.lang = st.selectbox("", langs, index=langs.index(st.session_state.lang), label_visibility="collapsed")
    
    t = translations[st.session_state.lang]
    apply_mobile_styles(t['dir'])
    
    # Text Header (No Logo)
    st.markdown(f"<div style='text-align: center; margin-bottom: 20px;'><h1>{t['title']}</h1></div>", unsafe_allow_html=True)

    if st.session_state.view == 'landing':
        st.markdown(f"<h3>{t['welcome']}</h3>", unsafe_allow_html=True)
        st.markdown(f"<p>{t['desc']}</p>", unsafe_allow_html=True)
        st.write("")
        if st.button(t['panty']): 
            st.session_state.view = 'measure'
            st.session_state.mode = 'panty'
            st.rerun()
        if st.button(t['bra']): 
            st.session_state.view = 'measure'
            st.session_state.mode = 'bra'
            st.rerun()

    elif st.session_state.view == 'measure':
        mode, step = st.session_state.mode, st.session_state.step
        key = ('waist' if step == 1 else 'hip') if mode == 'panty' else ('underbust' if step == 1 else 'bust')
            
        st.markdown(f"<h3>{t[key]}</h3>", unsafe_allow_html=True)
        st.markdown(f"<p>{t[key+'_info']}</p>", unsafe_allow_html=True)
        
        # Save measurement directly to initialized state
        state_key = f"val_{key}"
        st.session_state[state_key] = st.select_slider(
            "", 
            options=list(range(40, 161)), 
            value=st.session_state[state_key],
            key=f"slider_{key}"
        )
        
        current_val = st.session_state[state_key]
        
        st.markdown(f"""
            <div class="value-display">
                <span style="font-size: 4rem; font-weight: 900; line-height: 1;">{current_val}</span>
                <span style="font-size: 1rem; opacity: 0.5;">{t['cm']}</span>
            </div>
        """, unsafe_allow_html=True)
        
        if st.button(t['next'] if step == 1 else t['calculate']):
            if step == 1: 
                st.session_state.step = 2
                st.rerun()
            else:
                if mode == 'panty':
                    st.session_state.result = get_panty_size(st.session_state.val_hip)
                else:
                    st.session_state.result = get_bra_size(st.session_state.val_underbust, st.session_state.val_bust)
                st.session_state.view = 'result'
                st.rerun()
        
        if st.button(t['back']):
            if step == 2: st.session_state.step = 1; st.rerun()
            else: 
                st.session_state.view = 'landing'
                st.session_state.step = 1
                st.rerun()

    elif st.session_state.view == 'result':
        st.markdown(f"<h1>{t['result_title']}</h1>", unsafe_allow_html=True)
        st.markdown(f"""
            <div style="background-color: white; border-radius: 40px; padding: 3rem 1rem; text-align: center; border: 1.5px solid #E8DED2; margin: 20px 0;">
                <div style="font-size: 5.5rem; font-weight: 900; line-height: 1;">{st.session_state.result}</div>
                <div style="font-size: 0.7rem; font-weight: 700; color: #A18E81; letter-spacing: 3px; margin-top: 15px;">DZ / FR STANDARD</div>
            </div>
        """, unsafe_allow_html=True)
        
        if st.button(t['restart']):
            st.session_state.view = 'landing'
            st.session_state.step = 1
            st.rerun()

if __name__ == "__main__":
    main()