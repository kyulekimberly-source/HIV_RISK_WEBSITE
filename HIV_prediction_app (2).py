
import streamlit as st
import joblib
import pandas as pd
import streamlit.components.v1 as components


# ============================================================
# LOAD FINAL RANDOM FOREST MODEL
# ============================================================

model_path = "random_forest_HIV_15_questions_FINAL (2).joblib"

model = joblib.load(model_path)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="HIV Risk Prediction",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

.stApp {
    background-color: #E8F5E9;
}

.main-title {
    color: #1B5E20;
    font-size: 42px;
    font-weight: bold;
    text-align: center;
    margin-bottom: 5px;
}

.subtitle {
    color: #555555;
    font-size: 20px;
    text-align: center;
    margin-bottom: 25px;
}

.info-card {
    background-color: #F1F8E9;
    padding: 25px;
    border-radius: 15px;
    border-left: 7px solid #43A047;
    margin-bottom: 20px;
}

.result-card {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    border-left: 7px solid #43A047;
    text-align: center;
    margin-top: 20px;
    margin-bottom: 20px;
}

.stButton > button {
    width: 100%;
    background-color: #2E7D32;
    color: white;
    font-size: 18px;
    font-weight: bold;
    border-radius: 10px;
    padding: 12px;
    border: none;
}

.stButton > button:hover {
    background-color: #1B5E20;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# MAIN TITLE
# ============================================================

st.markdown(
    '<div class="main-title">🩺 HIV Risk Prediction</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">HIV Risk Screening for Youth Aged 15–24</div>',
    unsafe_allow_html=True
)


# ============================================================
# WELCOME SECTION
# ============================================================

st.markdown("""
<div class="info-card">

<h2>🌿 Welcome</h2>

<p>
This application uses a Random Forest machine learning model
to estimate an HIV risk category based on information
provided by the user.
</p>

<h4>🔮 Possible Outcomes</h4>

<p>🟢 <b>Low</b></p>
<p>🟡 <b>Moderate</b></p>
<p>🔴 <b>High</b></p>

<p>
This application is intended for educational and research
purposes. It does not replace HIV testing or professional
medical advice.
</p>

</div>
""", unsafe_allow_html=True)


# ============================================================
# HOW TO USE
# ============================================================

st.markdown("""
<div class="info-card">

<h3>📋 How to use this tool</h3>

<p>
Use the questions in the sidebar to provide information
about the youth aged 15–24.
</p>

<p>
After completing the questions, click
<b>🔍 Predict HIV Risk</b> to generate the model's prediction.
</p>

</div>
""", unsafe_allow_html=True)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("👤 Youth Information")

st.sidebar.write(
    "Please provide the following information:"
)


# ------------------------------------------------------------
# PERSONAL INFORMATION
# ------------------------------------------------------------

st.sidebar.markdown("### 👤 Personal Information")

age = st.sidebar.selectbox(
    "🎂 Age Group",
    ["15-17", "18-20", "21-24"]
)

gender = st.sidebar.selectbox(
    "⚧️ Gender",
    ["Female", "Male"]
)

education = st.sidebar.selectbox(
    "🎓 Level of Education",
    [
        "Primary",
        "Secondary",
        "College",
        "University",
        "Dropped Out"
    ]
)

marital_status = st.sidebar.selectbox(
    "💍 Marital Status",
    [
        "Single",
        "In a relationship",
        "Married",
        "Divorced",
        "Unknown/Not Reported"
    ]
)


# ------------------------------------------------------------
# HIV KNOWLEDGE
# ------------------------------------------------------------

st.sidebar.markdown("### 🧠 HIV Knowledge")

hiv_knowledge = st.sidebar.selectbox(
    "🧠 Overall Knowledge About HIV",
    ["High", "Low", "Moderate"]
)


# ------------------------------------------------------------
# HIV TESTING
# ------------------------------------------------------------

st.sidebar.markdown("### 🧪 HIV Testing")

testing = st.sidebar.selectbox(
    "🧪 Have you ever had an HIV test?",
    ["Yes", "No"]
)

testing_access = st.sidebar.selectbox(
    "🏥 Access to HIV Testing Services",
    [
        "Very easy",
        "Easy",
        "Difficult",
        "Very difficult"
    ]
)


# ------------------------------------------------------------
# HIV PREVENTION
# ------------------------------------------------------------

st.sidebar.markdown("### 🛡️ HIV Prevention")

prevention_knowledge = st.sidebar.selectbox(
    "🛡️ Knowledge of HIV Prevention Methods",
    ["High", "Low", "Moderate"]
)

prevention_location = st.sidebar.selectbox(
    "📍 Know Where to Obtain HIV Prevention Services?",
    ["Yes", "No", "Not sure"]
)

condoms = st.sidebar.selectbox(
    "🛡️ Have you ever heard of condoms?",
    ["Yes", "No"]
)

sti_knowledge = st.sidebar.selectbox(
    "🦠 Knowledge About STIs",
    ["High", "Low", "Moderate"]
)

prep = st.sidebar.selectbox(
    "💊 Have you ever heard of PrEP?",
    ["Yes", "No"]
)

pep = st.sidebar.selectbox(
    "💊 Have you ever heard of PEP?",
    ["Yes", "No"]
)


# ------------------------------------------------------------
# SEXUAL HEALTH
# ------------------------------------------------------------

st.sidebar.markdown("### ❤️ Sexual Health")

sexually_active = st.sidebar.selectbox(
    "❤️ Are you sexually active?",
    ["Yes", "No"]
)


# ------------------------------------------------------------
# PARTNER HIV KNOWLEDGE
# ------------------------------------------------------------

if marital_status in ["Married", "In a relationship"]:

    partner_hiv_knowledge = st.sidebar.selectbox(
        "🤝 Does your partner know about HIV?",
        ["Yes", "No"]
    )

else:

    partner_hiv_knowledge = "Not Applicable"


# ============================================================
# PREDICTION BUTTON
# ============================================================

if st.sidebar.button("🔍 Predict HIV Risk"):

    # --------------------------------------------------------
    # RESULT TITLE
    # --------------------------------------------------------

    st.markdown("""
    <div class="result-card">

    <h2>🔮 Prediction Result</h2>

    </div>
    """, unsafe_allow_html=True)


    # --------------------------------------------------------
    # CREATE INPUT DATA
    # --------------------------------------------------------

    input_data = {

        "Age of the respondent?": age,

        "Gender of the respondent?": gender,

        "Level of education?": education,

        "Marital Status?": marital_status,

        "How would you rate you overal knowledge about HIV?":
            hiv_knowledge,

        "Have you ever had an HIV test?":
            testing,

        "How easy is it for you to access HIV testing services?":
            testing_access,

        "How would you rate your knowledge of HIV prevention methods?":
            prevention_knowledge,

        "Do you know where to obtain HIV prevention services?":
            prevention_location,

        "Have you ever had of condoms?":
            condoms,

        "How would you rate your knowledge about sexually transmitted infection (STI'S)?":
            sti_knowledge,

        "Have you ever heard of PrEP?":
            prep,

        "Have you ever heard of PEP?":
            pep,

        "Are you sexually active?":
            sexually_active,

        "Does your partner know about HIV?":
            partner_hiv_knowledge
    }


    # --------------------------------------------------------
    # CONVERT TO DATAFRAME
    # --------------------------------------------------------

    input_df = pd.DataFrame([input_data])


    # --------------------------------------------------------
    # ONE-HOT ENCODING
    # --------------------------------------------------------

    input_encoded = pd.get_dummies(
        input_df,
        drop_first=False,
        dtype=int
    )


    # --------------------------------------------------------
    # MATCH MODEL FEATURES
    # --------------------------------------------------------

    model_features = model.feature_names_in_

    input_encoded = input_encoded.reindex(
        columns=model_features,
        fill_value=0
    )


    # --------------------------------------------------------
    # MAKE PREDICTION
    # --------------------------------------------------------

    prediction = model.predict(input_encoded)[0]


    # --------------------------------------------------------
    # DISPLAY RESULT
    # --------------------------------------------------------

    if prediction == "Low":

        st.success("🟢 LOW HIV RISK")

        st.write(
            "The model classified this input as a Low HIV risk."
        )


    elif prediction == "Moderate":

        st.warning("🟡 MODERATE HIV RISK")

        st.write(
            "The model classified this input as a Moderate HIV risk."
        )


    elif prediction == "High":

        st.error("🔴 HIGH HIV RISK")

        st.write(
            "The model classified this input as a High HIV risk."
        )


    else:

        st.info(
            f"🔮 Predicted HIV risk: {prediction}"
        )


    st.caption(
        "This is a machine-learning prediction for research and "
        "educational purposes. It is not an HIV diagnosis."
    )


# ============================================================
# HIV INFORMATION CHATBOT
# ============================================================

st.divider()

st.header("💬 HIV Information Chatbot")

st.write(
    "Ask questions about HIV, prevention, testing, PrEP, PEP, "
    "STIs, treatment, symptoms, and other HIV-related topics."
)


# ============================================================
# LANGUAGE SELECTION
# ============================================================

st.markdown("### 🌍 Language Selection")

language = st.selectbox(
    "Choose your language:",
    ["English", "Kiswahili"]
)


# ============================================================
# CHAT HISTORY
# ============================================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ------------------------------------------------------------
# DISPLAY PREVIOUS MESSAGES
# ------------------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])


# ============================================================
# CHAT INPUT
# ============================================================

if language == "English":

    user_question = st.chat_input(
        "Ask a question about HIV..."
    )

else:

    user_question = st.chat_input(
        "Uliza swali kuhusu HIV..."
    )


# ============================================================
# CHATBOT RESPONSE
# ============================================================

if user_question:

    # Save user question

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })


    question = user_question.lower()


    # ========================================================
    # ENGLISH CHATBOT
    # ========================================================

    if language == "English":

        # ----------------------------------------------------
        # WHAT IS HIV?
        # ----------------------------------------------------

        if "what is hiv" in question or question.strip() == "hiv":

            response = (
                "HIV stands for Human Immunodeficiency Virus. "
                "It attacks the body's immune system. "
                "With effective treatment, people living with HIV "
                "can live healthy lives."
            )


        # ----------------------------------------------------
        # WHAT IS AIDS?
        # ----------------------------------------------------

        elif "what is aids" in question:

            response = (
                "AIDS stands for Acquired Immunodeficiency Syndrome. "
                "It is the most advanced stage of untreated HIV infection. "
                "Effective HIV treatment can prevent HIV from progressing to AIDS."
            )


        # ----------------------------------------------------
        # HIV TRANSMISSION
        # ----------------------------------------------------

        elif (
            "transmitted" in question
            or "transmission" in question
            or "spread" in question
        ):

            response = (
                "HIV can be transmitted through certain infected body fluids, "
                "including blood, semen, vaginal fluids and breast milk. "
                "Transmission can be prevented through appropriate prevention "
                "measures and HIV treatment."
            )


        # ----------------------------------------------------
        # HOW HIV IS NOT TRANSMITTED
        # ----------------------------------------------------

        elif (
            "not transmitted" in question
            or "not spread" in question
            or "cannot get hiv" in question
        ):

            response = (
                "HIV is not spread through ordinary activities such as "
                "hugging, shaking hands, sharing food, or being near "
                "someone living with HIV."
            )


        # ----------------------------------------------------
        # HIV PREVENTION
        # ----------------------------------------------------

        elif (
            "prevent hiv" in question
            or "prevention" in question
            or "avoid hiv" in question
        ):

            response = (
                "HIV prevention can include HIV testing, condoms, PrEP, "
                "PEP after a possible exposure, avoiding sharing needles, "
                "and effective HIV treatment for people living with HIV."
            )


        # ----------------------------------------------------
        # HIV TESTING
        # ----------------------------------------------------

        elif (
            "test" in question
            or "testing" in question
        ):

            response = (
                "HIV testing is the only way to know your HIV status. "
                "Testing services are available at many health facilities "
                "and other approved testing locations."
            )


        # ----------------------------------------------------
        # WINDOW PERIOD
        # ----------------------------------------------------

        elif "window period" in question:

            response = (
                "The window period is the time after HIV infection when "
                "a test may not yet detect HIV. The length depends on "
                "the type of HIV test used."
            )


        # ----------------------------------------------------
        # PrEP
        # ----------------------------------------------------

        elif "prep" in question:

            response = (
                "PrEP stands for pre-exposure prophylaxis. "
                "It is HIV prevention medicine for people who do not "
                "have HIV and may have a higher chance of exposure."
            )


        # ----------------------------------------------------
        # PEP
        # ----------------------------------------------------

        elif "pep" in question:

            response = (
                "PEP stands for post-exposure prophylaxis. "
                "It is emergency HIV prevention medicine used after "
                "a possible exposure and should be started as soon as "
                "possible according to medical guidance."
            )


        # ----------------------------------------------------
        # CONDOMS
        # ----------------------------------------------------

        elif "condom" in question:

            response = (
                "Condoms are a barrier method that can help reduce "
                "the risk of HIV and some sexually transmitted infections "
                "when used correctly and consistently."
            )


        # ----------------------------------------------------
        # STIs
        # ----------------------------------------------------

        elif (
            "sti" in question
            or "std" in question
            or "sexually transmitted" in question
        ):

            response = (
                "STIs are infections that can be transmitted through "
                "sexual contact. Some STIs may increase the chance of "
                "HIV acquisition, so testing and appropriate treatment "
                "are important."
            )


        # ----------------------------------------------------
        # HIV SYMPTOMS
        # ----------------------------------------------------

        elif (
            "symptom" in question
            or "signs of hiv" in question
        ):

            response = (
                "Some people may have no noticeable symptoms, especially "
                "early in infection. Symptoms alone cannot confirm HIV. "
                "An HIV test is needed to know a person's status."
            )


        # ----------------------------------------------------
        # HIV TREATMENT
        # ----------------------------------------------------

        elif (
            "treatment" in question
            or "treat hiv" in question
        ):

            response = (
                "HIV is treated with antiretroviral therapy (ART). "
                "ART helps control HIV and protects the immune system. "
                "People taking effective treatment can live long, healthy lives."
            )


        # ----------------------------------------------------
        # HIV CURE
        # ----------------------------------------------------

        elif (
            "cure" in question
            or "curable" in question
        ):

            response = (
                "There is currently no widely available cure for HIV, "
                "but effective antiretroviral treatment can control the virus "
                "and help people live healthy lives."
            )


        # ----------------------------------------------------
        # ART
        # ----------------------------------------------------

        elif (
            "art" in question
            or "antiretroviral" in question
        ):

            response = (
                "ART means antiretroviral therapy. It is a combination "
                "of medicines used to control HIV and reduce the amount "
                "of virus in the body."
            )


        # ----------------------------------------------------
        # VIRAL LOAD
        # ----------------------------------------------------

        elif "viral load" in question:

            response = (
                "Viral load is the amount of HIV in a person's blood. "
                "Effective treatment can reduce the viral load to very "
                "low or undetectable levels."
            )


        # ----------------------------------------------------
        # U=U
        # ----------------------------------------------------

        elif (
            "u=u" in question
            or "undetectable" in question
        ):

            response = (
                "U=U means Undetectable = Untransmittable. "
                "When a person living with HIV maintains an undetectable "
                "viral load through effective treatment, HIV is not "
                "sexually transmitted."
            )


        # ----------------------------------------------------
        # HIV AND PREGNANCY
        # ----------------------------------------------------

        elif "pregnan" in question:

            response = (
                "With appropriate HIV care and treatment, the risk of "
                "passing HIV from a mother to her baby can be greatly reduced. "
                "Pregnant people should receive appropriate medical care."
            )


        # ----------------------------------------------------
        # HIV SERVICES
        # ----------------------------------------------------

        elif (
            "where can i get" in question
            or "where can i find" in question
            or "hiv services" in question
        ):

            response = (
                "HIV testing, prevention and treatment services can be "
                "available at health facilities and other approved "
                "health-service locations. A healthcare provider can "
                "help identify the appropriate service."
            )


        # ----------------------------------------------------
        # UNKNOWN QUESTION
        # ----------------------------------------------------

        else:

            response = (
                "I can provide information about HIV, HIV testing, "
                "prevention, PrEP, PEP, STIs, treatment, ART, viral load, "
                "U=U and related topics. Please ask a question about one "
                "of these topics."
            )


    # ========================================================
    # KISWAHILI CHATBOT
    # ========================================================

    else:

        # ----------------------------------------------------
        # HIV NI NINI?
        # ----------------------------------------------------

        if (
            "hiv ni nini" in question
            or question.strip() == "hiv"
        ):

            response = (
                "HIV ni virusi vinavyoshambulia mfumo wa kinga ya mwili. "
                "Kwa matibabu bora, mtu anayeishi na HIV anaweza kuishi "
                "maisha yenye afya."
            )


        # ----------------------------------------------------
        # AIDS NI NINI?
        # ----------------------------------------------------

        elif "aids ni nini" in question:

            response = (
                "AIDS ni hatua ya juu ya maambukizi ya HIV ambayo inaweza "
                "kutokea HIV ikiwa haitatibiwa. Matibabu bora ya HIV yanaweza "
                "kuzuia HIV kufikia hatua hii."
            )


        # ----------------------------------------------------
        # HIV HUENEA VIPI?
        # ----------------------------------------------------

        elif (
            "hiv huenezwa" in question
            or "hiv inaambukizwa" in question
            or "hiv huambukizwa" in question
        ):

            response = (
                "HIV inaweza kuambukizwa kupitia baadhi ya majimaji ya mwili "
                "yenye virusi, kama damu, shahawa, majimaji ya uke na maziwa "
                "ya mama. Njia mbalimbali za kuzuia maambukizi zinapatikana."
            )


        # ----------------------------------------------------
        # HIV HAIAMBUKIZWI VIPI?
        # ----------------------------------------------------

        elif (
            "haiambukizwi" in question
            or "haienei" in question
        ):

            response = (
                "HIV haiambukizwi kupitia shughuli za kawaida kama "
                "kukumbatiana, kusalimiana kwa mkono, kushirikiana chakula "
                "au kuwa karibu na mtu anayeishi na HIV."
            )


        # ----------------------------------------------------
        # KUZUIA HIV
        # ----------------------------------------------------

        elif (
            "kuzuia hiv" in question
            or "jinsi ya kuzuia" in question
        ):

            response = (
                "Njia za kuzuia HIV zinaweza kujumuisha kupima HIV, "
                "kutumia kondomu, PrEP, PEP baada ya uwezekano wa kuambukizwa, "
                "na matibabu bora kwa watu wanaoishi na HIV."
            )


        # ----------------------------------------------------
        # KUPIMA HIV
        # ----------------------------------------------------

        elif (
            "kupima hiv" in question
            or "kipimo cha hiv" in question
        ):

            response = (
                "Kupima HIV ndiyo njia ya kujua hali ya HIV ya mtu. "
                "Huduma za kupima zinapatikana katika vituo mbalimbali "
                "vya afya na maeneo yaliyoidhinishwa."
            )


        # ----------------------------------------------------
        # WINDOW PERIOD
        # ----------------------------------------------------

        elif "window period" in question:

            response = (
                "Window period ni muda baada ya maambukizi ambapo kipimo "
                "kinaweza bado kisigundue HIV. Muda hutegemea aina ya "
                "kipimo kilichotumika."
            )


        # ----------------------------------------------------
        # PrEP
        # ----------------------------------------------------

        elif "prep" in question:

            response = (
                "PrEP ni dawa ya kuzuia HIV kabla ya uwezekano wa "
                "kuambukizwa. Inatumika na watu ambao hawana HIV "
                "lakini wanaweza kuwa katika hatari ya kuambukizwa."
            )


        # ----------------------------------------------------
        # PEP
        # ----------------------------------------------------

        elif "pep" in question:

            response = (
                "PEP ni dawa ya dharura ya kuzuia HIV baada ya uwezekano "
                "wa kuambukizwa. Inapaswa kuanzishwa mapema iwezekanavyo "
                "kwa ushauri wa mtaalamu wa afya."
            )


        # ----------------------------------------------------
        # KONDOMU
        # ----------------------------------------------------

        elif "kondomu" in question:

            response = (
                "Kondomu ni njia ya kinga inayoweza kusaidia kupunguza "
                "hatari ya HIV na baadhi ya magonjwa ya zinaa."
            )


        # ----------------------------------------------------
        # STI
        # ----------------------------------------------------

        elif (
            "sti" in question
            or "magonjwa ya zinaa" in question
        ):

            response = (
                "STI ni maambukizi yanayoweza kuenezwa kupitia "
                "mawasiliano ya kingono. Baadhi ya STI zinaweza kuongeza "
                "hatari ya kupata HIV. Kupima na kupata matibabu ni muhimu."
            )


        # ----------------------------------------------------
        # DALILI ZA HIV
        # ----------------------------------------------------

        elif (
            "dalili" in question
            or "ishara" in question
        ):

            response = (
                "Baadhi ya watu wanaweza kutokuwa na dalili zinazoonekana, "
                "hasa mwanzoni. Dalili pekee haziwezi kuthibitisha HIV. "
                "Kipimo cha HIV kinahitajika kujua hali ya mtu."
            )


        # ----------------------------------------------------
        # MATIBABU
        # ----------------------------------------------------

        elif (
            "matibabu" in question
            or "kutibu hiv" in question
        ):

            response = (
                "HIV hutibiwa kwa dawa za antiretroviral therapy (ART). "
                "Dawa hizi husaidia kudhibiti HIV na kulinda mfumo wa kinga."
            )


        # ----------------------------------------------------
        # HIV INATIBIKA?
        # ----------------------------------------------------

        elif (
            "hiv inatibika" in question
            or "hiv ina dawa" in question
        ):

            response = (
                "Kwa sasa hakuna tiba inayopatikana kwa ujumla ya kuondoa "
                "HIV kabisa mwilini. Hata hivyo, ART hudhibiti virusi na "
                "husaidia watu wanaoishi na HIV kuishi maisha yenye afya."
            )


        # ----------------------------------------------------
        # ART
        # ----------------------------------------------------

        elif (
            "art" in question
            or "antiretroviral" in question
        ):

            response = (
                "ART ni kifupi cha antiretroviral therapy. Ni dawa zinazotumika "
                "kudhibiti HIV na kupunguza kiwango cha virusi mwilini."
            )


        # ----------------------------------------------------
        # VIRAL LOAD
        # ----------------------------------------------------

        elif (
            "viral load" in question
            or "kiasi cha virusi" in question
        ):

            response = (
                "Viral load ni kiasi cha HIV kilichopo kwenye damu. "
                "Matibabu bora yanaweza kupunguza viral load hadi kiwango "
                "kisichogundulika."
            )


        # ----------------------------------------------------
        # U=U
        # ----------------------------------------------------

        elif (
            "u=u" in question
            or "undetectable" in question
        ):

            response = (
                "U=U maana yake ni Undetectable = Untransmittable. "
                "Mtu anayeishi na HIV akiwa na viral load isiyogundulika "
                "kutokana na matibabu bora haambukizi HIV kupitia ngono."
            )


        # ----------------------------------------------------
        # HIV NA UJAUZITO
        # ----------------------------------------------------

        elif (
            "ujauzito" in question
            or "mjamzito" in question
        ):

            response = (
                "Kwa huduma na matibabu sahihi ya HIV, hatari ya mama "
                "kumwambukiza mtoto HIV inaweza kupunguzwa sana. "
                "Mjamzito anapaswa kupata huduma sahihi za afya."
            )


        # ----------------------------------------------------
        # HIV SERVICES
        # ----------------------------------------------------

        elif (
            "huduma za hiv" in question
            or "huduma za afya" in question
        ):

            response = (
                "Huduma za kupima, kuzuia na kutibu HIV zinapatikana "
                "katika vituo mbalimbali vya afya na maeneo yaliyoidhinishwa. "
                "Mtoa huduma wa afya anaweza kusaidia kuelekeza huduma sahihi."
            )


        # ----------------------------------------------------
        # UNKNOWN QUESTION
        # ----------------------------------------------------

        else:

            response = (
                "Naweza kutoa taarifa kuhusu HIV, kupima HIV, "
                "kinga, PrEP, PEP, STI, matibabu, ART, viral load "
                "na U=U. Tafadhali uliza swali kuhusu mojawapo ya mada hizi."
            )


    # ========================================================
    # SAVE CHATBOT RESPONSE
    # ========================================================

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })


    # ========================================================
    # REFRESH CHAT
    # ========================================================

    st.rerun()

