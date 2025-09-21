import streamlit as st
import pyttsx3
import os
import threading
import time

def show():
    st.header("🗣️ Voice-enabled Local Language Assistant")
    st.markdown("Get predictions and recommendations in Telugu, Hindi, or English with text-to-speech")
    
    # Language selection
    col1, col2 = st.columns(2)
    
    with col1:
        language = st.selectbox(
            "Select Language:",
            ["English", "Hindi", "Telugu"]
        )
        
        voice_speed = st.slider(
            "Voice Speed:",
            min_value=50, max_value=200, value=150
        )
    
    with col2:
        voice_gender = st.selectbox(
            "Voice Type:",
            ["Default", "Male", "Female"]
        )
        
        auto_speak = st.checkbox(
            "Auto-speak responses",
            value=False
        )
    
    # Quick actions
    st.markdown("### 🎯 Quick Voice Commands")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🌾 Get Crop Status", type="primary"):
            message = get_crop_status_message(language)
            display_and_speak(message, language, voice_speed, auto_speak)
    
    with col2:
        if st.button("🌤️ Weather Summary"):
            message = get_weather_summary(language)
            display_and_speak(message, language, voice_speed, auto_speak)
    
    with col3:
        if st.button("💰 Market Prices"):
            message = get_market_summary(language)
            display_and_speak(message, language, voice_speed, auto_speak)
    
    # Custom message input
    st.markdown("### 💬 Custom Message")
    
    custom_message = st.text_area(
        "Enter your message:",
        placeholder="Type your message here...",
        height=100
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔊 Speak Message") and custom_message:
            translated_message = translate_message(custom_message, language)
            display_and_speak(translated_message, language, voice_speed, True)
    
    with col2:
        if st.button("🔄 Translate Only") and custom_message:
            translated_message = translate_message(custom_message, language)
            st.success(f"**Translated:** {translated_message}")
    
    # Pre-defined farming advice
    st.markdown("### 📚 Common Farming Advice")
    
    advice_categories = {
        "Irrigation Tips": "irrigation_tips",
        "Fertilizer Application": "fertilizer_advice",
        "Pest Control": "pest_control",
        "Harvest Guidelines": "harvest_guidelines",
        "Soil Health": "soil_health"
    }
    
    selected_advice = st.selectbox(
        "Select advice category:",
        list(advice_categories.keys())
    )
    
    if st.button("🎙️ Get Advice"):
        advice_key = advice_categories[selected_advice]
        message = get_farming_advice(advice_key, language)
        display_and_speak(message, language, voice_speed, auto_speak)
    
    # Voice settings test
    st.markdown("### 🔧 Voice Settings Test")
    
    test_message = get_test_message(language)
    
    if st.button("🎵 Test Voice Settings"):
        display_and_speak(test_message, language, voice_speed, True)
    
    # Recent voice messages
    if 'voice_history' not in st.session_state:
        st.session_state.voice_history = []
    
    if st.session_state.voice_history:
        st.markdown("### 📝 Recent Voice Messages")
        
        for i, (timestamp, lang, message) in enumerate(reversed(st.session_state.voice_history[-5:])):
            with st.expander(f"🕐 {timestamp} - {lang}"):
                st.write(message)
                if st.button(f"🔊 Repeat", key=f"repeat_{i}"):
                    speak_text(message, lang, voice_speed)

def display_and_speak(message, language, speed, should_speak):
    """Display message and optionally speak it"""
    
    # Display the message
    st.success(f"**{language}:** {message}")
    
    # Add to history
    timestamp = time.strftime("%H:%M:%S")
    if 'voice_history' not in st.session_state:
        st.session_state.voice_history = []
    
    st.session_state.voice_history.append((timestamp, language, message))
    
    # Speak the message if enabled
    if should_speak:
        speak_text(message, language, speed)

def speak_text(text, language, speed):
    """Convert text to speech"""
    
    try:
        # Initialize TTS engine
        engine = pyttsx3.init()
        
        # Set properties
        engine.setProperty('rate', speed)
        
        # Get available voices
        voices = engine.getProperty('voices')
        
        # Set voice based on language (simplified)
        if language == "Hindi" and len(voices) > 1:
            engine.setProperty('voice', voices[1].id)
        elif language == "Telugu" and len(voices) > 2:
            engine.setProperty('voice', voices[2].id if len(voices) > 2 else voices[0].id)
        else:
            engine.setProperty('voice', voices[0].id)
        
        # Speak in a separate thread to avoid blocking
        def speak_async():
            engine.say(text)
            engine.runAndWait()
        
        thread = threading.Thread(target=speak_async)
        thread.daemon = True
        thread.start()
        
        st.info("🔊 Speaking...")
        
    except Exception as e:
        st.error(f"Voice synthesis error: {str(e)}")
        st.info("💡 Note: Voice features may not work in all environments")

def get_crop_status_message(language):
    """Get crop status message in selected language"""
    
    messages = {
        "English": "Your crops are in good health. Current growth stage is vegetative with 85% plant vigor. Recommend continuing current irrigation schedule.",
        "Hindi": "आपकी फसलें अच्छी स्थिति में हैं। वर्तमान विकास चरण वानस्पतिक है और पौधों की शक्ति 85% है। वर्तमान सिंचाई कार्यक्रम जारी रखने की सिफारिश।",
        "Telugu": "మీ పంటలు మంచి ఆరోగ్యంతో ఉన్నాయి. ప్రస్తుత పెరుగుదల దశ వృక్షసంబంధమైనది మరియు మొక్కల శక్తి 85%. ప్రస్తుత నీటిపారుదల వేళాపట్టిని కొనసాగించాలని సిఫార్సు."
    }
    
    return messages.get(language, messages["English"])

def get_weather_summary(language):
    """Get weather summary in selected language"""
    
    messages = {
        "English": "Today's weather: Temperature 28°C, humidity 65%, light rainfall expected in evening. Good conditions for crop growth.",
        "Hindi": "आज का मौसम: तापमान 28°C, आर्द्रता 65%, शाम को हल्की बारिश की संभावना। फसल वृद्धि के लिए अच्छी स्थितियां।",
        "Telugu": "నేటి వాతావరణం: ఉష్ణోగ్రత 28°C, తేమ 65%, సాయంత్రం తేలికపాటి వర్షం అవకాశం. పంట పెరుగుదలకు మంచి పరిస్థితులు."
    }
    
    return messages.get(language, messages["English"])

def get_market_summary(language):
    """Get market price summary in selected language"""
    
    messages = {
        "English": "Current market prices: Wheat ₹25/kg, Rice ₹30/kg, prices stable. Good time to sell wheat, hold rice for better rates.",
        "Hindi": "वर्तमान बाजार भाव: गेहूं ₹25/किग्रा, चावल ₹30/किग्रा, भाव स्थिर। गेहूं बेचने का अच्छा समय, बेहतर भाव के लिए चावल रोकें।",
        "Telugu": "ప్రస్తుత మార్కెట్ ధరలు: గోధుమ ₹25/కిలో, బియ్యం ₹30/కిలో, ధరలు స్థిరంగా ఉన్నాయి. గోధుమ అమ్మడానికి మంచి సమయం, మంచి రేట్లకు బియ్యం పట్టుకోండి."
    }
    
    return messages.get(language, messages["English"])

def translate_message(message, target_language):
    """Simple translation function (in real implementation, use translation API)"""
    
    # This is a simplified translation - in production, use Google Translate API or similar
    if target_language == "English":
        return message
    elif target_language == "Hindi":
        # Simple word replacements for demo
        translations = {
            "crop": "फसल", "water": "पानी", "soil": "मिट्टी",
            "fertilizer": "उर्वरक", "harvest": "कटाई", "weather": "मौसम",
            "good": "अच्छा", "bad": "बुरा", "healthy": "स्वस्थ"
        }
        
        translated = message.lower()
        for eng, hindi in translations.items():
            translated = translated.replace(eng, hindi)
        return translated
    
    elif target_language == "Telugu":
        # Simple word replacements for demo
        translations = {
            "crop": "పంట", "water": "నీరు", "soil": "మట్టి",
            "fertilizer": "ఎరువు", "harvest": "కోత", "weather": "వాతావరణం",
            "good": "మంచి", "bad": "చెడు", "healthy": "ఆరోగ్యకరమైన"
        }
        
        translated = message.lower()
        for eng, telugu in translations.items():
            translated = translated.replace(eng, telugu)
        return translated
    
    return message

def get_farming_advice(advice_type, language):
    """Get farming advice in selected language"""
    
    advice_dict = {
        "irrigation_tips": {
            "English": "Water plants early morning or evening. Check soil moisture before watering. Drip irrigation saves 40% water.",
            "Hindi": "पौधों को सुबह जल्दी या शाम को पानी दें। पानी देने से पहले मिट्टी की नमी जांचें। ड्रिप सिंचाई से 40% पानी बचता है।",
            "Telugu": "మొక్కలకు తెల్లవారుజామున లేదా సాయంత్రం నీరు పెట్టండి. నీరు పెట్టే ముందు మట్టి తేమను తనిఖీ చేయండి. డ్రిప్ ఇరిగేషన్ 40% నీరు ఆదా చేస్తుంది."
        },
        "fertilizer_advice": {
            "English": "Apply fertilizers during cool hours. Split nitrogen application in 3 doses. Use organic compost for better soil health.",
            "Hindi": "ठंडे समय में उर्वरक डालें। नाइट्रोजन को 3 बार में बांटकर दें। बेहतर मिट्टी स्वास्थ्य के लिए जैविक खाद का उपयोग करें।",
            "Telugu": "చల్లని గంటలలో ఎరువులు వేయండి. నైట్రోజన్ అప్లికేషన్‌ను 3 డోసులుగా విభజించండి. మంచి మట్టి ఆరోగ్యం కోసం సేంద్రీయ కంపోస్ట్ ఉపయోగించండి."
        },
        "pest_control": {
            "English": "Scout fields regularly for pests. Use yellow sticky traps. Encourage beneficial insects with flowering plants.",
            "Hindi": "कीटों के लिए नियमित रूप से खेतों की जांच करें। पीले चिपचिपे जाल का उपयोग करें। फूल वाले पौधों से लाभकारी कीड़ों को बढ़ावा दें।",
            "Telugu": "తెగుళ్ల కోసం క్షేత్రాలను క్రమం తప్పకుండా స్కౌట్ చేయండి. పసుపు జిగటి ఉచ్చులను ఉపయోగించండి. పుష్పించే మొక్కలతో ప్రయోజనకరమైన కీటకాలను ప్రోత్సహించండి."
        },
        "harvest_guidelines": {
            "English": "Harvest during dry weather. Check crop maturity indicators. Store in clean, dry conditions to prevent spoilage.",
            "Hindi": "सूखे मौसम में कटाई करें। फसल परिपक्वता संकेतकों की जांच करें। खराब होने से बचने के लिए साफ, सूखी जगह पर भंडारण करें।",
            "Telugu": "పొడి వాతావరణంలో కోత చేయండి. పంట పరిపక్వత సూచికలను తనిఖీ చేయండి. చెడిపోకుండా ఉండటానికి శుభ్రమైన, పొడి పరిస్థితుల్లో నిల్వ చేయండి."
        },
        "soil_health": {
            "English": "Test soil pH annually. Add organic matter to improve soil structure. Practice crop rotation to maintain soil fertility.",
            "Hindi": "वार्षिक रूप से मिट्टी का pH परीक्षण करें। मिट्टी की संरचना सुधारने के लिए जैविक पदार्थ जोड़ें। मिट्टी की उर्वरता बनाए रखने के लिए फसल चक्र अपनाएं।",
            "Telugu": "సంవత్సరానికి ఒకసారి మట్టి pH పరీక్షించండి. మట్టి నిర్మాణాన్ని మెరుగుపరచడానికి సేంద్రీయ పదార్థాలను జోడించండి. మట్టి సారవంతత్వాన్ని కాపాడుకోవడానికి పంట మార్పిడిని అభ్యసించండి."
        }
    }
    
    advice = advice_dict.get(advice_type, {})
    return advice.get(language, advice.get("English", "Advice not available"))

def get_test_message(language):
    """Get test message for voice settings"""
    
    messages = {
        "English": "This is a test of the voice assistant. The system is working correctly.",
        "Hindi": "यह वॉयस असिस्टेंट का परीक्षण है। सिस्टम सही तरीके से काम कर रहा है।",
        "Telugu": "ఇది వాయిస్ అసిస్టెంట్ పరీక్ష. సిస్టమ్ సరిగ్గా పని చేస్తోంది."
    }
    
    return messages.get(language, messages["English"])
