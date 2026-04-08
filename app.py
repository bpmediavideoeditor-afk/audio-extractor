from flask import Flask, request, send_file, render_template_string
from moviepy.editor import VideoFileClip
import os
import uuid

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Audio Extractor Pro</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body style="font-family: Arial; text-align:center; padding:30px;">
    <h1>Audio Extractor Pro</h1>
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="video" required><br><br>

        <select name="format">
            <option value="mp3">MP3</option>
            <option value="wav">WAV</option>
            <option value="aac">AAC</option>
        </select><br><br>

        <button type="submit">Convert & Download</button>
    </form>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files['video']
        audio_format = request.form.get('format', 'mp3')

        if file:
            unique_name = str(uuid.uuid4())
            filename = unique_name + "_" + file.filename
            video_path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(video_path)

            output_path = os.path.join(OUTPUT_FOLDER, unique_name + "." + audio_format)

            video = VideoFileClip(video_path)
            video.audio.write_audiofile(output_path)
            video.close()

            return send_file(output_path, as_attachment=True)

    return render_template_string(HTML)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
