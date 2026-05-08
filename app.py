from flask import Flask, redirect, url_for, session, jsonify
from authlib.integrations.flask_client import OAuth

app = Flask(__name__)
# Set a secret key for session management
app.secret_key = "SECRET_KEY" 

oauth = OAuth(app)

# Configure GitHub OAuth
github = oauth.register(
    name='github',
    client_id='Ov23liJD3YWq8IHiUS38',
    client_secret='501ba3493aa6479635515e81f2cf2e042da2e61c',
    access_token_url='https://github.com/login/oauth/access_token',
    authorize_url='https://github.com/login/oauth/authorize',
    api_base_url='https://api.github.com/',
    client_kwargs={'scope': 'user:email'},
)

# Create Login Route
@app.route('/login')
def login():
    redirect_uri = url_for('callback', _external=True)
    return github.authorize_redirect(redirect_uri)

# Create Callback Route
@app.route('/callback')
def callback():
    token = github.authorize_access_token()
    resp = github.get('user')
    user_data = resp.json()
    
    session['user'] = user_data
    return redirect('/profile')

# Protected API
@app.route('/profile')
def profile():
    user = session.get('user')
    if not user:
        # Handle unauthorized access
        return "Unauthorized", 401
    return jsonify(user)

# New protected route
@app.get('/api/secure-data')
def secure_data():
    if 'user' not in session:
        return "Unauthorized Access to Secure Data", 401
    return jsonify({"data": "Encrypted system integration payload", "status": "Success"})

# Logout Route
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=5000)