import random
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def get_market_data(status):
    # Base Market Prices per 100kg (Quintal)
    if status == "Warning: Low Production":
        base_data = [
            {"crop": "Pearl Millet", "company": "NutriGrain Ltd.", "contact": "+91 98765 00101", "price": 2775},
            {"crop": "Sorghum", "company": "Global Feed Corp", "contact": "+91 78452 98547", "price": 3699},
            {"crop": "Chickpeas", "company": "PulseConnect India", "contact": "+91 98547 02563", "price": 5400},
            {"crop": "Cowpea", "company": "Green Protein Co.", "contact": "+91 84624 59742", "price": 6200},
            {"crop": "Finger Millet", "company": "EcoMillets Pvt.", "contact": "+91 74584 08954", "price": 4886},
        ]
    else:
        base_data = [
            {"crop": "Hybrid Maize", "company": "AgriFeed Solutions", "contact": "+91 95879 58497", "price": 2400},
            {"crop": "Basmati Rice", "company": "Royal Exports", "contact": "+91 84967 08745", "price": 8500},
            {"crop": "Sugarcane", "company": "Unity Sugar Mills", "contact": "+91 88765 89547", "price": 3500},
            {"crop": "Cotton", "company": "TexVeda Fabrics", "contact": "+91 78458 27854", "price": 7200},
            {"crop": "Soybean", "company": "OilSeed Industries", "contact": "+91 86954 00200", "price": 5167},
        ]
    
    # Simulate Daily Fluctuation (+/- 3%)
    for item in base_data:
        variation = random.uniform(0.97, 1.03)
        item['price'] = int(item['price'] * variation)
    return base_data

@app.route('/', methods=['GET', 'POST'])
def index():
    latest_entry = None
    status = ""
    market_list = []
    benchmarks = [{'farmer': 'Regional Average', 'yield': 65.0}, {'farmer': 'Top Producer', 'yield': 92.0}]

    if request.method == 'POST':
        if 'clear' in request.form:
            return redirect(url_for('index'))

        name = request.form.get('farmer_name')
        rain = float(request.form.get('rainfall', 0))
        temp = float(request.form.get('temp', 0))
        moist = float(request.form.get('moisture', 0))
        
        yield_val = max(0, round((rain * 0.4) + (moist * 0.4) - (abs(temp - 25) * 0.2), 2))
        status = "Stable" if yield_val >= 60 else "Warning: Low Production"
        
        market_list = get_market_data(status)
        latest_entry = {'farmer': name, 'rain': rain, 'temp': temp, 'moist': moist, 'yield': yield_val}

    return render_template('index.html', latest=latest_entry, benchmarks=benchmarks, status=status, market_list=market_list)

if __name__ == '__main__':
    app.run(debug=True)