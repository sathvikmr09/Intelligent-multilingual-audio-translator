import os
import streamlit as st
from dotenv import load_dotenv
from pipeline import LANGUAGES, transcribe, translate, synthesize

load_dotenv()
st.set_page_config(page_title='LinguaVoice AI', page_icon='🎙️', layout='wide')
st.title('🎙️ LinguaVoice AI')
st.caption('SPEECH RECOGNITION  /  GEMINI TRANSLATION  /  VOICE SYNTHESIS')
st.write('Speak in one language. Listen in another.')
with st.sidebar:
    st.header('Configuration')
    key = st.text_input('Gemini API key', value=os.getenv('GEMINI_API_KEY',''), type='password')
    model = st.text_input('Gemini model', value=os.getenv('GEMINI_MODEL','gemini-2.5-flash'))
    st.caption('Your audio is sent to Google speech recognition, text to Gemini and translated text to gTTS. Avoid sensitive recordings.')
    st.markdown('[Get a Gemini API key](https://aistudio.google.com/apikey)')
a,b = st.columns(2)
source = a.selectbox('Source language', list(LANGUAGES))
target = b.selectbox('Target language', list(LANGUAGES), index=1)
mode = st.radio('Input method', ['Record microphone','Upload audio','Type text'], horizontal=True)
audio = None
text = ''
if mode == 'Record microphone':
    audio = st.audio_input('Record a short message')
elif mode == 'Upload audio':
    audio = st.file_uploader('Upload WAV, AIFF or native FLAC', type=['wav','aiff','aif','flac'])
else:
    text = st.text_area('Text to translate')
if st.button('Translate', type='primary', use_container_width=True):
    st.session_state.pop('result', None)
    try:
        if mode != 'Type text':
            if audio is None: raise ValueError('Record or upload audio first.')
            if audio.size > 10*1024*1024: raise ValueError('Use an audio file under 10 MB.')
            with st.spinner('Recognizing speech…'):
                text = transcribe(audio.getvalue(), source)
        with st.spinner('Translating…'):
            translated = translate(text, source, target, key, model)
        st.session_state.result = (text, translated, source, target, None)
        with st.spinner('Generating audio…'):
            output = synthesize(translated, target)
        st.session_state.result = (text, translated, source, target, output)
    except Exception as exc:
        st.error(f'Processing failed ({type(exc).__name__}). Check your audio format, internet connection, language and API configuration.')
if 'result' in st.session_state:
    original, translated, src, dst, output = st.session_state.result
    a,b = st.columns(2)
    with a:
        st.subheader(f'Original · {src}')
        st.write(original)
    with b:
        st.subheader(f'Translation · {dst}')
        st.write(translated)
    if output:
        st.audio(output, format='audio/mp3')
        st.download_button('Download translated MP3', output, 'translation.mp3', 'audio/mpeg')
    st.download_button('Download translated text', translated, 'translation.txt')
