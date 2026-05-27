import os
from flask import Flask, render_template_string
import mysql.connector

app = Flask(__name__)

# Ultra Fancy HTML/CSS/JS Template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>✨ HarmonyHub | Premium Music Database</title>
    <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Space Grotesk', sans-serif;
            overflow-x: hidden;
            position: relative;
        }

        /* Animated gradient background */
        .animated-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: linear-gradient(-45deg, #0f0c29, #302b63, #24243e, #0f0c29);
            background-size: 400% 400%;
            animation: gradientShift 15s ease infinite;
            z-index: -2;
        }

        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Floating particles */
        .particles {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            overflow: hidden;
        }

        .particle {
            position: absolute;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 50%;
            animation: float linear infinite;
        }

        @keyframes float {
            0% {
                transform: translateY(100vh) rotate(0deg);
                opacity: 0;
            }
            10% { opacity: 1; }
            90% { opacity: 1; }
            100% {
                transform: translateY(-100vh) rotate(360deg);
                opacity: 0;
            }
        }

        /* Glow effect */
        .glow {
            position: fixed;
            top: 50%;
            left: 50%;
            width: 300px;
            height: 300px;
            background: radial-gradient(circle, rgba(120, 80, 200, 0.3), transparent);
            border-radius: 50%;
            transform: translate(-50%, -50%);
            animation: pulse 4s ease-in-out infinite;
            pointer-events: none;
            z-index: -1;
        }

        @keyframes pulse {
            0%, 100% { transform: translate(-50%, -50%) scale(1); opacity: 0.3; }
            50% { transform: translate(-50%, -50%) scale(1.5); opacity: 0.1; }
        }

        /* Main container */
        .container {
            max-width: 1300px;
            margin: 0 auto;
            padding: 40px 20px;
            position: relative;
            z-index: 1;
        }

        /* Header with 3D effect */
        .header {
            text-align: center;
            margin-bottom: 60px;
            perspective: 1000px;
        }

        .header h1 {
            font-size: 4.5rem;
            font-weight: 700;
            background: linear-gradient(135deg, #fff, #a855f7, #ec4899, #fff);
            background-size: 300% 300%;
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
            animation: textGradient 5s ease infinite;
            letter-spacing: -0.02em;
            transform: translateZ(30px);
        }

        @keyframes textGradient {
            0%, 100% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
        }

        .header .subtitle {
            color: rgba(255, 255, 255, 0.7);
            font-size: 1.2rem;
            margin-top: 15px;
            letter-spacing: 2px;
        }

        .header .stats {
            display: flex;
            justify-content: center;
            gap: 30px;
            margin-top: 30px;
        }

        .stat {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            padding: 10px 20px;
            border-radius: 50px;
            font-size: 0.9rem;
            color: white;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }

        /* 3D Card Grid */
        .card-grid {
            display: flex;
            gap: 30px;
            justify-content: center;
            margin-bottom: 60px;
            flex-wrap: wrap;
            perspective: 1000px;
        }

        .card-3d {
            background: rgba(255, 255, 255, 0.08);
            backdrop-filter: blur(20px);
            border-radius: 25px;
            padding: 40px 35px;
            text-align: center;
            cursor: pointer;
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            border: 1px solid rgba(255, 255, 255, 0.2);
            width: 240px;
            position: relative;
            overflow: hidden;
        }

        .card-3d::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
            transition: left 0.5s;
        }

        .card-3d:hover::before {
            left: 100%;
        }

        .card-3d:hover {
            transform: translateY(-15px) rotateX(5deg) scale(1.05);
            box-shadow: 0 30px 50px rgba(0, 0, 0, 0.5);
            border-color: rgba(168, 85, 247, 0.6);
        }

        .card-icon {
            font-size: 4rem;
            margin-bottom: 20px;
            display: inline-block;
            animation: iconFloat 3s ease-in-out infinite;
        }

        @keyframes iconFloat {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-10px); }
        }

        .card-3d:nth-child(1) .card-icon { animation-delay: 0s; }
        .card-3d:nth-child(2) .card-icon { animation-delay: 0.2s; }
        .card-3d:nth-child(3) .card-icon { animation-delay: 0.4s; }

        .card-3d h3 {
            color: white;
            font-size: 1.6rem;
            font-weight: 600;
            margin-bottom: 10px;
        }

        .card-3d p {
            color: rgba(255, 255, 255, 0.6);
            font-size: 0.9rem;
        }

        /* Data section with glass morphism */
        .data-section {
            background: rgba(255, 255, 255, 0.08);
            backdrop-filter: blur(20px);
            border-radius: 30px;
            padding: 35px;
            border: 1px solid rgba(255, 255, 255, 0.2);
            animation: slideUp 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55);
            transition: all 0.3s ease;
        }

        @keyframes slideUp {
            from {
                opacity: 0;
                transform: translateY(50px) scale(0.95);
            }
            to {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }

        .data-section h2 {
            color: white;
            font-size: 2rem;
            margin-bottom: 25px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .data-section h2 i {
            font-size: 2rem;
            color: #a855f7;
        }

        /* Premium Table */
        .premium-table {
            width: 100%;
            border-collapse: collapse;
            overflow-x: auto;
            display: block;
        }

        .premium-table thead tr {
            background: linear-gradient(135deg, rgba(168, 85, 247, 0.3), rgba(236, 72, 153, 0.3));
            border-radius: 15px;
        }

        .premium-table th {
            padding: 18px 15px;
            text-align: left;
            color: white;
            font-weight: 600;
            font-size: 0.95rem;
            letter-spacing: 0.5px;
        }

        .premium-table td {
            padding: 14px 15px;
            color: rgba(255, 255, 255, 0.9);
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            transition: all 0.3s ease;
        }

        .premium-table tbody tr:hover {
            background: rgba(168, 85, 247, 0.2);
            transform: scale(1.01);
        }

        /* Back button */
        .btn-back {
            margin-top: 30px;
            background: linear-gradient(135deg, #a855f7, #ec4899);
            color: white;
            border: none;
            padding: 14px 35px;
            border-radius: 50px;
            cursor: pointer;
            font-size: 1rem;
            font-weight: 600;
            display: inline-flex;
            align-items: center;
            gap: 10px;
            transition: all 0.3s ease;
            box-shadow: 0 5px 20px rgba(168, 85, 247, 0.4);
        }

        .btn-back:hover {
            transform: translateX(-5px);
            box-shadow: 0 8px 30px rgba(168, 85, 247, 0.6);
        }

        /* Loading animation */
        .loading-wrapper {
            text-align: center;
            padding: 60px;
        }

        .vinyl {
            width: 80px;
            height: 80px;
            border-radius: 50%;
            background: conic-gradient(from 0deg, #a855f7, #ec4899, #a855f7);
            animation: spin 1s linear infinite;
            margin: 0 auto 20px;
            box-shadow: 0 0 30px rgba(168, 85, 247, 0.5);
        }

        @keyframes spin {
            100% { transform: rotate(360deg); }
        }

        .loading-text {
            color: white;
            font-size: 1.1rem;
        }

        /* Footer */
        .footer {
            text-align: center;
            margin-top: 50px;
            padding: 20px;
            color: rgba(255, 255, 255, 0.5);
            font-size: 0.85rem;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
        }

        /* Responsive */
        @media (max-width: 768px) {
            .header h1 { font-size: 2.5rem; }
            .card-3d { width: 180px; padding: 25px; }
            .card-icon { font-size: 2.5rem; }
            .card-3d h3 { font-size: 1.2rem; }
            .data-section { padding: 20px; }
            .premium-table th, .premium-table td { padding: 8px; font-size: 0.8rem; }
        }
    </style>
</head>
<body>
    <div class="animated-bg"></div>
    <div class="particles" id="particles"></div>
    <div class="glow"></div>

    <div class="container">
        <div class="header">
            <h1>✨ HarmonyHub</h1>
            <div class="subtitle">PREMIUM MUSIC DATABASE</div>
            <div class="stats">
                <div class="stat"><i class="fas fa-microphone-alt"></i> 6 Artists</div>
                <div class="stat"><i class="fas fa-compact-disc"></i> 6 Albums</div>
                <div class="stat"><i class="fas fa-music"></i> 6 Songs</div>
            </div>
        </div>

        <div class="card-grid">
            <div class="card-3d" onclick="loadData('artists')">
                <div class="card-icon"><i class="fas fa-microphone-alt"></i></div>
                <h3>Artists</h3>
                <p>Discover legendary voices</p>
            </div>
            <div class="card-3d" onclick="loadData('albums')">
                <div class="card-icon"><i class="fas fa-album-collection"></i></div>
                <h3>Albums</h3>
                <p>Explore masterpieces</p>
            </div>
            <div class="card-3d" onclick="loadData('songs')">
                <div class="card-icon"><i class="fas fa-headphones"></i></div>
                <h3>Songs</h3>
                <p>Stream the hits</p>
            </div>
        </div>

        <div id="dataDisplay">
            <div class="data-section">
                <div class="loading-wrapper">
                    <div class="vinyl"></div>
                    <div class="loading-text">🎵 Ready to explore music? Click any card 🎵</div>
                </div>
            </div>
        </div>

        <div class="footer">
            <p><i class="fas fa-docker"></i> Dockerized • <i class="fas fa-database"></i> MySQL • <i class="fab fa-aws"></i> Ready for AWS</p>
        </div>
    </div>

    <script>
        // Generate floating particles
        function createParticles() {
            const container = document.getElementById('particles');
            const particleCount = 50;
            
            for (let i = 0; i < particleCount; i++) {
                const particle = document.createElement('div');
                particle.classList.add('particle');
                const size = Math.random() * 5 + 2;
                particle.style.width = size + 'px';
                particle.style.height = size + 'px';
                particle.style.left = Math.random() * 100 + '%';
                particle.style.animationDuration = Math.random() * 10 + 5 + 's';
                particle.style.animationDelay = Math.random() * 5 + 's';
                container.appendChild(particle);
            }
        }

        async function loadData(type) {
            const display = document.getElementById('dataDisplay');
            display.innerHTML = `
                <div class="data-section">
                    <div class="loading-wrapper">
                        <div class="vinyl"></div>
                        <div class="loading-text">🎧 Loading ${type}...</div>
                    </div>
                </div>
            `;
            
            try {
                const response = await fetch(`/api/${type}`);
                const data = await response.json();
                
                let title = '';
                let icon = '';
                let columns = [];
                let rows = [];
                
                if (type === 'artists') {
                    title = 'Featured Artists';
                    icon = 'fa-microphone-alt';
                    columns = ['ID', 'First Name', 'Last Name', 'Birthday', 'Collaborations'];
                    rows = data.map(a => [a.ArtistID, a.FName, a.LName || '—', a.BDay, a.Collabs || '—']);
                } else if (type === 'albums') {
                    title = 'Album Collection';
                    icon = 'fa-album-collection';
                    columns = ['ID', 'Album Title', 'Artist'];
                    rows = data.map(a => [a.AlbumID, a.AlbumTitle, a.Artist]);
                } else if (type === 'songs') {
                    title = 'Song Library';
                    icon = 'fa-music';
                    columns = ['ID', 'Song Title', 'Album'];
                    rows = data.map(s => [s.SongID, s.SongTitle, s.AlbumTitle]);
                }
                
                let tableHTML = `
                    <div class="data-section">
                        <h2><i class="fas ${icon}"></i> ${title}</h2>
                        <table class="premium-table">
                            <thead>
                                <tr>
                                    ${columns.map(col => `<th>${col}</th>`).join('')}
                                </tr>
                            </thead>
                            <tbody>
                                ${rows.map(row => `
                                    <tr>
                                        ${row.map(cell => `<td>${cell}</td>`).join('')}
                                    </tr>
                                `).join('')}
                            </tbody>
                        </table>
                        <button class="btn-back" onclick="resetView()">
                            <i class="fas fa-arrow-left"></i> Back to Menu
                        </button>
                    </div>
                `;
                
                display.innerHTML = tableHTML;
            } catch (error) {
                display.innerHTML = `
                    <div class="data-section">
                        <div style="text-align: center; padding: 40px;">
                            <i class="fas fa-exclamation-triangle" style="font-size: 3rem; color: #ec4899;"></i>
                            <p style="color: white; margin-top: 20px;">❌ Failed to load data. Please try again.</p>
                        </div>
                    </div>
                `;
                console.error('Error:', error);
            }
        }
        
        function resetView() {
            const display = document.getElementById('dataDisplay');
            display.innerHTML = `
                <div class="data-section">
                    <div class="loading-wrapper">
                        <div class="vinyl"></div>
                        <div class="loading-text">🎵 Ready to explore music? Click any card 🎵</div>
                    </div>
                </div>
            `;
        }

        // Initialize
        createParticles();
    </script>
</body>
</html>
"""

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER', 'root'),
        password=os.environ.get('DB_PASSWORD', ''),
        database=os.environ.get('DB_NAME', 'MusicApp')
    )

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/artists')
def api_artists():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM Artist')
    artists = cursor.fetchall()
    cursor.close()
    conn.close()
    return artists

@app.route('/api/albums')
def api_albums():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT Album.AlbumID, Album.AlbumTitle, CONCAT(Artist.FName, ' ', Artist.LName) AS Artist
        FROM Album 
        JOIN Artist ON Album.ArtistID = Artist.ArtistID
    ''')
    albums = cursor.fetchall()
    cursor.close()
    conn.close()
    return albums

@app.route('/api/songs')
def api_songs():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT Song.SongID, Song.SongTitle, Album.AlbumTitle
        FROM Song 
        JOIN Album ON Song.AlbumID = Album.AlbumID
    ''')
    songs = cursor.fetchall()
    cursor.close()
    conn.close()
    return songs

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)