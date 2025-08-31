import openai
import os
import sys
import argparse
from dotenv import load_dotenv
from pydub import AudioSegment

def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(description="Convert text to speech using OpenAI TTS")
    parser.add_argument("--voice", default="alloy", choices=["alloy", "echo", "fable", "onyx", "nova", "shimmer"], 
                       help="Voice to use (default: alloy)")
    parser.add_argument("--speed", type=float, default=0.9, help="Playback speed (default: 0.9)")
    parser.add_argument("--model", default="tts-1-hd", choices=["tts-1", "tts-1-hd"], 
                       help="TTS model to use (default: tts-1-hd)")
    parser.add_argument("--input", default="input.txt", help="Input text file (default: input.txt)")
    
    args = parser.parse_args()
    
    # Configuration
    speed = args.speed
    model = args.model
    voice = args.voice
    input_path = args.input
    output_dir = "output"
    output_path = f"{output_dir}/output_{voice}_{speed}.mp3"
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Load .env variables
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("Error: OPENAI_API_KEY not found in .env file")
        print("Please create a .env file with: OPENAI_API_KEY=your_api_key_here")
        sys.exit(1)
    
    openai.api_key = api_key
    
    # Check if input file exists
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' not found")
        sys.exit(1)
    
    # Read text from input file
    try:
        with open(input_path, "r", encoding="utf-8") as file:
            input_text = file.read().strip()
    except Exception as e:
        print(f"Error reading input file: {e}")
        sys.exit(1)
    
    # Basic validation
    if not input_text:
        print("Error: Input file is empty!")
        sys.exit(1)
    
    # Call OpenAI TTS API
    print(f"🎤 Generating voice '{voice}' with model '{model}'...")
    try:
        response = openai.audio.speech.create(
            model=model,
            voice=voice,
            input=input_text
        )
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        sys.exit(1)
    
    # Save output to file
    try:
        with open(output_path, "wb") as out_file:
            out_file.write(response.content)
    except Exception as e:
        print(f"Error saving audio file: {e}")
        sys.exit(1)
    
    # Apply speed adjustment if needed
    if speed != 1.0:
        print(f"🐢 Adjusting playback speed to {speed}x...")
        try:
            sound = AudioSegment.from_file(output_path)
            slowed = sound._spawn(sound.raw_data, overrides={
                "frame_rate": int(sound.frame_rate * speed)
            }).set_frame_rate(sound.frame_rate)
            slowed.export(output_path, format="mp3")
        except Exception as e:
            print(f"Error adjusting speed: {e}")
            sys.exit(1)
    
    print(f"✅ Audio saved as: {output_path}")

if __name__ == "__main__":
    main()
