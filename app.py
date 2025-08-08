from flask import Flask, render_template, request, redirect, send_from_directory, url_for
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
import time
import random
import string

app = Flask(__name__)
CORS(app)  # CORS desteği ekle

# Konfigürasyon
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'mp4', 'mov', 'avi'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB limit

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

def allowed_file(filename):
    """Dosya uzantısının izin verilen türlerde olup olmadığını kontrol eder"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def generate_unique_filename(original_filename):
    """Benzersiz dosya adı oluşturur"""
    name, ext = os.path.splitext(original_filename)
    timestamp = int(time.time())
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
    return f"{timestamp}_{random_str}{ext}"

@app.route('/')
def index():
    files = os.listdir(app.config['UPLOAD_FOLDER'])
    files = [f for f in files if f.lower().endswith(tuple(ALLOWED_EXTENSIONS))]
    return render_template('index.html', files=files)

@app.route('/upload', methods=['POST'])
def upload():
    if 'files' not in request.files:
        return "Dosya bulunamadı", 400

    files = request.files.getlist('files')  # Birden fazla dosyayı alır

    if not files or all(file.filename == '' for file in files):
        return "Dosya seçilmedi", 400

    saved_files = []
    for file in files:
        if file.filename.strip() == '':
            continue  # Boş seçimleri atla
            
        if file and allowed_file(file.filename):
            # Dosya boyutunu kontrol et
            file.seek(0, 2)  # Dosyanın sonuna git
            file_size = file.tell()  # Dosya boyutunu al
            file.seek(0)  # Dosyanın başına geri dön
            
            if file_size > MAX_FILE_SIZE:
                return f"{file.filename} dosyası çok büyük (maksimum 50MB)", 400
            
            # Benzersiz dosya adı oluştur
            original_filename = secure_filename(file.filename)
            unique_filename = generate_unique_filename(original_filename)
            
            # Dosyayı kaydet
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
            file.save(file_path)
            saved_files.append(unique_filename)
        else:
            return f"{file.filename} dosya türüne izin verilmiyor. İzin verilen türler: {', '.join(ALLOWED_EXTENSIONS)}", 400

    if not saved_files:
        return "Geçerli bir dosya yüklenmedi", 400

    return redirect(url_for('thanks'))

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/thanks')
def thanks():
    return render_template('thanks.html')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
