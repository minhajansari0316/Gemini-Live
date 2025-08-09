import os
import elevenlabs
from elevenlabs.client import ElevenLabs
import subprocess
import platform


ElEVENLABS_API_KEY = os.environ["ElEVENLABS_API_KEY"] = ""


def text_to_speech_with_elevenlabs(input_text, output_filepath):
    client=ElevenLabs(api_key=ElEVENLABS_API_KEY)
    audio=client.text_to_speech.convert(
        text= input_text,
        voice_id="ZF6FPAbjXT4488VcRRnw", #"JBFqnCBsd6RMkjVDRZzb",
        model_id="eleven_multilingual_v2",
        output_format= "mp3_22050_32",
    )
    elevenlabs.save(audio, output_filepath)
    os_name = platform.system()
    
    import subprocess
import platform
import os

os_name = platform.system()
output_filepath = "final.mp3"  # Change to your actual file path

try:
    if os_name == "Darwin":  # macOS
        subprocess.run(['afplay', output_filepath])

    elif os_name == "Windows":  # Windows
        if output_filepath.lower().endswith('.wav'):
            subprocess.run([
                'powershell',
                '-c',
                f'(New-Object Media.SoundPlayer "{os.path.abspath(output_filepath)}").PlaySync();'
            ])
        else:
            powershell_script = f'''
            $player = New-Object -ComObject WMPlayer.OCX;
            $media = $player.newMedia("{os.path.abspath(output_filepath)}");
            $player.controls.play();
            Start-Sleep -Seconds [math]::Ceiling($media.duration + 1);
            '''
            subprocess.run(['powershell', '-Command', powershell_script], shell=True)

    elif os_name == "Linux":  # Linux
        if output_filepath.lower().endswith('.mp3'):
            subprocess.run(['ffplay', '-nodisp', '-autoexit', output_filepath])
        else:
            subprocess.run(['aplay', output_filepath])  # for .wav

    else:
        raise OSError("Unsupported operating system")

except Exception as e:
    print(f"An error occurred while trying to play the audio: {e}")



from gtts import gTTS

def text_to_speech_with_gtts(input_text, output_filepath):
    language="en"

    audioobj= gTTS(
        text=input_text,
        lang=language,
        slow=False
    )
    audioobj.save(output_filepath)
    os_name = platform.system()
    try:
        if os_name == "Darwin":  # macOS
            subprocess.run(['afplay', output_filepath])
        elif os_name == "Windows":  # Windows
            subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'])
        elif os_name == "Linux":  # Linux
            subprocess.run(['aplay', output_filepath])  # Alternative: use 'mpg123' or 'ffplay'
        else:
            raise OSError("Unsupported operating system")
    except Exception as e:
        print(f"An error occurred while trying to play the audio: {e}")


#input_text = "Hi, I am doing fine, how are you? This is a test for AI with Hassan"
#output_filepath = "test_text_to_speech.mp3"
#text_to_speech_with_elevenlabs(input_text, output_filepath)
#text_to_speech_with_gtts(input_text, output_filepath)