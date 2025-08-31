# Story Telling TTS

A simple text-to-speech converter using OpenAI's TTS API with customizable voices and playback speed.

## Features

- 🎤 Multiple voice options (alloy, echo, fable, onyx, nova, shimmer)
- ⚡ Adjustable playback speed
- 🎯 High-quality TTS-1-HD model support
- 📝 Simple text file input
- 🔧 Command-line interface

## Installation

1. Clone the repository:
```bash
git clone https://github.com/MaazAsghar85/story-telling-tts.git
cd story-telling-tts
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your OpenAI API key:
```
OPENAI_API_KEY=your_api_key_here
```

## Usage

### Basic Usage
```bash
python tts_converter.py
```
Uses default settings: alloy voice, 0.9x speed, input.txt

### Custom Options
```bash
# Different voice
python tts_converter.py --voice nova

# Custom speed
python tts_converter.py --speed 1.2

# Different model (faster, lower quality)
python tts_converter.py --model tts-1

# Custom input file
python tts_converter.py --input my_story.txt

# Combine options
python tts_converter.py --voice shimmer --speed 0.8 --model tts-1-hd
```

### Available Voices
- `alloy` - Neutral, balanced voice
- `echo` - Warm, friendly voice
- `fable` - Storytelling voice
- `onyx` - Deep, authoritative voice
- `nova` - Bright, energetic voice
- `shimmer` - Soft, gentle voice

### Models
- `tts-1` - Faster, lower quality
- `tts-1-hd` - Slower, high quality (default)

## Output

Audio files are saved in the `output/` directory with the naming format:
`output_{voice}_{speed}.mp3`

Example: `output_alloy_0.9.mp3`

## Requirements

- Python 3.7+
- OpenAI API key
- Internet connection

## License

This project is licensed under the MIT License - see the LICENSE file for details.
