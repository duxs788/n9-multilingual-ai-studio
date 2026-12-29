from audio_input import prepare_audio
import os
import tempfile
from pathlib import Path
import streamlit as st
from subtitle_core import parse_srt, export, validate

st.set_page_config(page_title="N8 Studio", page_icon="🎙️", layout="wide")
st.title("N8 / Multilingual AI Studio")
st.caption("Local-first transcription & subtitle review · v0.1.1")
st.session_state.setdefault("segments", [])
st.session_state.setdefault("generation", 0)

@st.cache_resource
def model_for(size, device):
    from faster_whisper import WhisperModel
    return WhisperModel(size, device=device, compute_type="float16" if device=="cuda" else "int8")

with st.sidebar:
    st.header("Processing")
    size=st.selectbox("Model", ["tiny","base","small","medium"], index=2)
    device=st.radio("Device", ["cpu","cuda"])
    language=st.selectbox("Spoken language", ["auto","pt","en","es","fr","de","it","ja","zh"])
    mode=st.radio("Task", ["Transcribe source language","Translate speech to English"])
    st.caption("First AI run downloads a model. CUDA needs a compatible NVIDIA runtime.")
    st.info("Only process media you are authorized to use. Review all AI output.")

media=st.file_uploader("Audio or video",type=["mp3","wav","m4a","ogg","flac","mp4","mov","webm","mkv"])
srt=st.file_uploader("Or import SRT",type=["srt"])
if srt and st.button("Import subtitles"):
    try:
        st.session_state.segments=parse_srt(srt.getvalue().decode("utf-8-sig"))
        st.session_state.generation += 1
    except Exception as error: st.error(str(error))

if media:
    if Path(media.name).suffix.lower() in [".mp4",".mov",".webm",".mkv"]: st.video(media)
    else: st.audio(media)
    if st.button("Process locally",type="primary"):
        path=None
        try:
            with st.spinner("Loading model and processing media..."):
                with tempfile.NamedTemporaryFile(delete=False,suffix=Path(media.name).suffix) as temp:
                    temp.write(media.getbuffer()); path=temp.name
                model=model_for(size,device)
                segments,info=model.transcribe(prepare_audio(path),language=None if language=="auto" else language,task="translate" if mode.startswith("Translate") else "transcribe",vad_filter=True)
                st.session_state.segments=[{"start":round(x.start,3),"end":round(x.end,3),"text":x.text.strip()} for x in segments if x.end>x.start]
                st.session_state.generation += 1
            st.success(f"Detected language: {info.language}. Review the generated segments.")
        except Exception as error:
            st.error(f"Processing failed: {error}")
        finally:
            if path: os.unlink(path)

st.subheader("Review segments")
if st.session_state.segments:
    edited=st.data_editor(st.session_state.segments, num_rows="dynamic", use_container_width=True,
        key=f"edit_{st.session_state.generation}",
        column_config={"start":st.column_config.NumberColumn("Start (s)",min_value=0.,format="%.3f"),
                       "end":st.column_config.NumberColumn("End (s)",min_value=0.,format="%.3f"),
                       "text":st.column_config.TextColumn("Transcript",width="large")})
    try:
        rows=validate(edited)
        cols=st.columns(4)
        for col,fmt,mime in zip(cols,["srt","txt","csv","json"],["application/x-subrip","text/plain","text/csv","application/json"]):
            col.download_button(f"Export {fmt.upper()}",export(rows,fmt),f"n8-transcript.{fmt}",mime)
    except (ValueError,TypeError,KeyError) as error:
        st.warning(f"Fix the segment values before exporting: {error}")
else:
    st.info("Import a subtitle file or process media to start reviewing.")
