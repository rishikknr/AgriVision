from flask import Flask, render_template, jsonify
from database import get_latest_data
import time

app = Flask(__name__)

@app.route('/')
def index():
    """Renders the main dashboard page."""
    return render_template('index.html')

@app.route('/api/latest_data')
def api_latest_data():
    """API endpoint to fetch the latest sensor data."""
    data = get_latest_data(limit=20)
    
    # Format timestamp for display
    for record in data:
        record['display_time'] = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(record['timestamp']))
        
    return jsonify(data)

if __name__ == '__main__':
    # Note: In a real deployment, the mqtt_listener.py would run in a separate process
    # or thread. For simplicity, we assume it's running elsewhere.
    print("Starting Flask Web Dashboard...")
    app.run(host='0.0.0.0', port=5000, debug=True)

# --- End of server_dashboard/app.py ---
