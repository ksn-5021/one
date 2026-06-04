# Install the library first: pip install gtts

from gtts import gTTS
import os

# A list of Telugu vowels (Achulu) as an example
telugu_letters = ['అ', 'ఆ', 'ఇ', 'ఈ', 'ఉ', 'ఊ', 'ఋ', 'ఎ', 'ఏ', 'ఐ', 'ఒ', 'ఓ', 'ఔ']

# Create a folder to save your files
output_dir = "./telugu_tts_audio"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Generate an individual audio file for each letter
for index, letter in enumerate(telugu_letters):
    # Set language to Telugu ('te')
    tts = gTTS(text=letter, lang='te', slow=True) 
    
    # Save the file
    file_path = os.path.join(output_dir, f"letter_{index + 1}.mp3")
    tts.save(file_path)
    print(f"Saved: {file_path} for letter {letter}")
