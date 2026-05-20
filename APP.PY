import streamlit as st
import random
from midiutil import MIDIFile

st.title("🎵 AI Music Generation")
st.write("Click the button to generate a simple AI music tune.")

notes = [60, 62, 64, 65, 67, 69, 71, 72]

def generate_music():
    midi = MIDIFile(1)
    midi.addTempo(0, 0, 120)

    time = 0
    for i in range(16):
        note = random.choice(notes)
        duration = random.choice([0.5, 1, 1.5])
        volume = random.randint(70, 110)
        midi.addNote(0, 0, note, time, duration, volume)
        time += duration

    file_name = "generated_music.mid"
    with open(file_name, "wb") as output_file:
        midi.writeFile(output_file)

    return file_name

if st.button("Generate Music"):
    file_path = generate_music()
    st.success("Music generated successfully!")

    with open(file_path, "rb") as file:
        st.download_button(
            label="Download Music File",
            data=file,
            file_name="generated_music.mid",
            mime="audio/midi"
        )