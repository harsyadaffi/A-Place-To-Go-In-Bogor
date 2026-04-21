"""
A PLACE TO GO IN BOGOR - WITH TIKTOK LINKS
"""

from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime

# ========== INIT FLASK ==========
app = Flask(__name__)
app.config['SECRET_KEY'] = 'bogor-places'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///places.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'

db = SQLAlchemy(app)

# ========== DATABASE MODEL ==========
class Place(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=False)
    address = db.Column(db.String(300), nullable=False)
    opening_hours = db.Column(db.String(100))
    price_range = db.Column(db.String(50))
    contact = db.Column(db.String(100))
    google_maps_url = db.Column(db.String(500))
    tiktok_url = db.Column(db.String(500))  # ✅ KOLOM BARU UNTUK TIKTOK
    image_filename = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.now)

# ========== SAMPLE DATA ==========
def get_sample_data():
    """Create sample data for Bogor with TikTok links"""
    return [
        # NGOPI KALCER
        {
            'name': 'Kopi Nako Kebon Jati',
            'category': 'Ngopi kalcer',
            'description': 'Warung kopi tradisional dengan suasana alam yang asri.',
            'address': 'Jl. Perjuangan Kp. Legok Gadong No.Desa, Pasir Angin, Kec. Megamendung, Kabupaten Bogor',
            'opening_hours': '07:00 - 22:00',
            'price_range': 'Rp 25.000 – 50.000 per orang',
            'contact': '082110480004',
            'google_maps_url': 'https://maps.app.goo.gl/LY8ev8RDEmVgqgzD8',
            'tiktok_url': 'https://www.tiktok.com/@tibatibakesini/video/7576825783893691656',
            'image_filename': 'kopi-nako.webp'
        },
        {
            'name': 'UD DJaya Malabar',
            'category': 'Ngopi kalcer',
            'description': 'Kedai kopi legendaris di tengah kota Bogor.',
            'address': 'Jl. Taman Malabar No.13, Bogor Tengah',
            'opening_hours': '07:00 - 22:00',
            'price_range': 'Rp 25.000 – 50.000 per orang',
            'contact': '081511693653',
            'google_maps_url': 'https://maps.app.goo.gl/LY8ev8RDEmVgqgzD8',
            'tiktok_url': 'https://www.tiktok.com/@ud.djaya/video/7480879372908399877',
            'image_filename': 'djaya-malabar.webp'
        },
        
        # KEMBALI KE ALAM
        {
            'name': 'Kebun Raya Bogor',
            'category': 'Kembali ke alam',
            'description': 'Kebun botani terbesar dan tertua di Indonesia.',
            'address': 'Jl. Otto Iskandardinata No.13, Bogor Tengah',
            'opening_hours': '07:00 - 16:00',
            'price_range': 'Rp 15.500 - 25.500',
            'contact': 'https://tiketkebunraya.id/',
            'google_maps_url': 'https://maps.app.goo.gl/7CruBq6JjIu70z5UV',
            'tiktok_url': 'https://www.tiktok.com/@aurorafinds_/video/7595206839315352850',
            'image_filename': 'kebun-raya.webp'
        },
        {
            'name': 'Taman Safari Indonesia Bogor',
            'category': 'Kembali ke alam',
            'description': 'Kebun binatang drive-thru terbesar di Indonesia.',
            'address': 'Jalan Kapten Harun Kabir No.724, Cisarua',
            'opening_hours': '08:30 - 17:00',
            'price_range': 'Rp 150.000 - 255.000',
            'contact': 'https://tamansafari.com/taman-safari-bogor/booking/',
            'google_maps_url': 'https://maps.app.goo.gl/JfBWwqndiG0Sr1pfD',
            'tiktok_url': 'https://www.tiktok.com/@monica.eveline/video/7529130702378470674',
            'image_filename': 'taman-safari.webp'
        },
        
        # KULINERIKUY
        {
            'name': 'Toge Goreng H. Gebro',
            'category': 'Kulinerikuy',
            'description': 'Kuliner legendaris Bogor sejak 1978.',
            'address': 'Pasar Anyar, Jl. Dewi Sartika No.35, Bogor Tengah',
            'opening_hours': '10:00 - 17:00',
            'price_range': 'Rp 1.000 - 25.000',
            'contact': '087870446099',
            'google_maps_url': 'https://maps.app.goo.gl/BAM7Fw2XcX0UKHW0P',
            'tiktok_url': 'https://www.tiktok.com/@amelia.kuliner/video/7503784329571601669',
            'image_filename': 'toge-goreng.webp'
        },
        {
            'name': 'Doclang 405 (Cabang Jembatan Merah)',
            'category': 'Kulinerikuy',
            'description': 'Doclang khas Bogor dengan bumbu kacang yang gurih.',
            'address': 'Jl. Raya Gn. Batu, Gunungbatu, Bogor Barat',
            'opening_hours': '24 Jam',
            'price_range': 'Rp 1.000 - 25.000',
            'contact': '088294999524',
            'google_maps_url': 'https://maps.app.goo.gl/ATVThfnqD8SXLotNr',
            'tiktok_url': 'https://www.tiktok.com/@enjoybogor_/video/7460756288713116933',
            'image_filename': 'doclang.webp'
        }
    ]

# ========== ROUTES ==========
@app.route('/')
def index():
    """Home page"""
    categories = [
        {'id': 1, 'name': 'Ngopi kalcer', 'icon': '☕', 'description': 'Tempat ngopi Bogor'},
        {'id': 2, 'name': 'Kembali ke alam', 'icon': '🌳', 'description': 'Wisata alam Bogor'},
        {'id': 3, 'name': 'Kulinerikuy', 'icon': '🍽️', 'description': 'Kuliner khas Bogor'}
    ]
    
    try:
        places = Place.query.limit(6).all()
        total_places = Place.query.count()
    except:
        places = []
        total_places = 0
    
    return render_template('index.html',
                         categories=categories,
                         places=places,
                         total_places=total_places,
                         title="A Place To Go In Bogor")

@app.route('/place/<int:place_id>')
def place_detail(place_id):
    """Place detail page"""
    try:
        place = Place.query.get(place_id)
        if not place:
            return "Place not found", 404
    except:
        # Fallback data
        sample_data = get_sample_data()
        if place_id <= len(sample_data):
            data = sample_data[place_id - 1]
            class DummyPlace:
                pass
            place = DummyPlace()
            for key, value in data.items():
                setattr(place, key, value)
            place.id = place_id
        else:
            return "Place not found", 404
    
    return render_template('place_detail.html',
                         place=place,
                         title=f"{place.name}")

@app.route('/category/<category_name>')
def category_places(category_name):
    """Category page"""
    try:
        places = Place.query.filter_by(category=category_name).all()
    except:
        places = []
    
    categories = [
        {'id': 1, 'name': 'Ngopi kalcer', 'icon': '☕'},
        {'id': 2, 'name': 'Kembali ke alam', 'icon': '🌳'},
        {'id': 3, 'name': 'Kulinerikuy', 'icon': '🍽️'}
    ]
    
    return render_template('category.html',
                         places=places,
                         category_name=category_name,
                         categories=categories,
                         title=f"{category_name}")

# ========== INIT DATABASE ==========
def init_database():
    with app.app_context():
        try:
            # HAPUS SEMUA TABEL (jika ada)
            db.drop_all()
            print("🗑️  Old tables dropped")
            
            # BUAT TABEL BARU
            db.create_all()
            print("✅ New database tables created!")
            
            # TAMBAH DATA SAMPLE
            sample_data = get_sample_data()
            for data in sample_data:
                place = Place(
                    name=data['name'],
                    category=data['category'],
                    description=data['description'],
                    address=data['address'],
                    opening_hours=data['opening_hours'],
                    price_range=data['price_range'],
                    contact=data['contact'],
                    google_maps_url=data['google_maps_url'],
                    tiktok_url=data['tiktok_url'],  # ✅ TAMBAH TIKTOK URL
                    image_filename=data['image_filename']
                )
                db.session.add(place)
            
            db.session.commit()
            print(f"✅ {len(sample_data)} sample places added!")
            print(f"📊 Total places: {Place.query.count()}")
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    return True

# ========== RUN APP ==========
if __name__ == '__main__':
    # Create folders
    os.makedirs('static/uploads', exist_ok=True)
    os.makedirs('static/images', exist_ok=True)
    
    print("\n" + "="*50)
    print("🌿 BOGOR PLACES WEBSITE - WITH TIKTOK 🌿")
    print("="*50)
    
    # Initialize database
    if init_database():
        print("✅ Database ready!")
    else:
        print("❌ Database failed, trying to continue...")
    
    print("\n👉 Open: http://localhost:5000")
    print("="*50 + "\n")
    
    app.run(debug=True, port=5000)