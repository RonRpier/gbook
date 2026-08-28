from flask import Flask, render_template_string, request, redirect, url_for, session
import json
import os
import random
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'super_secret_gbook_pro_dad'

USERS_FILE = 'users.json'
MSG_FILE = 'messages.json'
TEMP_USERS_FILE = 'temp_users.json'

def load_data(filename):
    if not os.path.exists(filename):
        return []
    with open(filename, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_data(filename, data):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

base_style = '''
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * { box-sizing: border-box; }
        body { font-family: 'Inter', system-ui, sans-serif; background: #f8fafc; color: #1e293b; margin: 0; padding: 0; }
        .auth-wrapper { display: flex; justify-content: center; align-items: center; min-height: 100vh; background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%); padding: 20px; }
        .auth-card { background: #ffffff; padding: 35px; width: 100%; max-width: 400px; border-radius: 16px; box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1); }
        .auth-card h2 { color: #1e293b; text-align: center; margin-top: 0; font-size: 24px; font-weight: 800; }
        label { font-size: 13px; font-weight: 600; color: #475569; display: block; margin-bottom: 6px; }
        input[type="text"], input[type="password"], textarea { width: 100%; padding: 12px 14px; margin-bottom: 16px; border: 1px solid #cbd5e1; border-radius: 8px; font-size: 14px; background: #f8fafc; }
        input:focus, textarea:focus { border-color: #3b82f6; background: #fff; outline: none; box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15); }
        .btn { width: 100%; padding: 12px; border: none; border-radius: 8px; font-size: 14px; font-weight: 600; cursor: pointer; text-align: center; display: block; text-decoration: none; }
        .btn-primary { background: #3b82f6; color: white; }
        .btn-success { background: #10b981; color: white; margin-top: 10px; }
        .btn-danger { background: #ef4444; color: white; padding: 6px 14px; font-size: 13px; border-radius: 6px; text-decoration: none; font-weight: 600; }
        .error { background: #fee2e2; color: #991b1b; padding: 10px; border-radius: 8px; font-size: 13px; margin-bottom: 16px; text-align: center; font-weight: 500; }
        navbar { background: #ffffff; border-bottom: 1px solid #e2e8f0; padding: 15px 30px; display: flex; justify-content: space-between; align-items: center; position: sticky; top: 0; z-index: 100; }
        .brand { font-size: 20px; font-weight: 800; color: #3b82f6; display: flex; align-items: center; gap: 8px; }
        .dashboard-container { max-width: 1100px; margin: 25px auto; display: flex; gap: 24px; padding: 0 15px; }
        .sidebar { width: 260px; flex-shrink: 0; }
        .ad-widget { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 20px; text-align: center; margin-bottom: 20px; }
        .ad-widget h4 { margin: 0 0 10px 0; font-size: 14px; color: #64748b; text-transform: uppercase; }
        .ad-box-content { background: #f1f5f9; border: 2px dashed #cbd5e1; border-radius: 8px; padding: 20px 10px; color: #64748b; font-size: 13px; }
        .feed-main { flex: 1; }
        .post-box-card { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 20px; margin-bottom: 20px; }
        .msg-card { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 16px; margin-bottom: 12px; display: flex; gap: 14px; align-items: flex-start; }
        .avatar { width: 40px; height: 40px; background: #3b82f6; color: white; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 16px; flex-shrink: 0; }
        .msg-body { flex: 1; }
        .msg-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px; }
        .msg-name { font-weight: 700; color: #0f172a; font-size: 14px; }
        .msg-time { font-size: 11px; color: #94a3b8; }
        .msg-text { color: #334155; font-size: 14px; line-height: 1.5; word-break: break-word; margin: 0; }
        @media (max-width: 850px) { .dashboard-container { flex-direction: column; } .sidebar { width: 100%; display: flex; gap: 15px; } }
    </style>
'''

@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        identifier = request.form.get('identifier')
        password = request.form.get('password')
        users = load_data(USERS_FILE)
        logged_in_user = next((u for u in users if u.get('identifier') == identifier and u.get('password') == password), None)
        if logged_in_user:
            session['user_name'] = logged_in_user['name']
            return redirect(url_for('chat_room'))
        else:
            error = "Mali ang Email/Number o Password!"
    return render_template_string(f'''
    <!DOCTYPE html>
    <html><head><title>Login - Gbook</title>{base_style}</head>
    <body>
        <div class="auth-wrapper"><div class="auth-card">
            <h2>📖 Gbook</h2>
            {{% if error %}}<div class="error">{{{{ error }}}}</div>{{% endif %}}
            <form method="POST">
                <label>Gmail o Cellphone #:</label>
                <input type="text" name="identifier" required placeholder="email@gmail.com o 09xxxxxxxxx">
                <label>Password:</label>
                <input type="password" name="password" required placeholder="••••••••">
                <button type="submit" class="btn btn-primary">Sign In</button>
            </form>
            <a href="/signup" class="btn btn-success">Create New Account</a>
        </div></div>
    </body></html>
    ''', error=error)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    error = None
    if request.method == 'POST':
        name = request.form.get('name')
        identifier = request.form.get('identifier')
        password = request.form.get('password')
        users = load_data(USERS_FILE)
        if any(u.get('identifier') == identifier for u in users):
            error = "Naa na'y nakarehistro gamit kining Email o Number!"
        else:
            code = str(random.randint(100000, 999999))
            temp_users = load_data(TEMP_USERS_FILE)
            temp_users = [u for u in temp_users if u.get('identifier') != identifier]
            temp_users.append({'name': name, 'identifier': identifier, 'password': password, 'code': code})
            save_data(TEMP_USERS_FILE, temp_users)
            session['verify_id'] = identifier
            session['debug_code'] = code
            return redirect(url_for('verify_code'))
    return render_template_string(f'''
    <!DOCTYPE html>
    <html><head><title>Sign Up - Gbook</title>{base_style}</head>
    <body>
        <div class="auth-wrapper"><div class="auth-card">
            <h2>📖 Join Gbook</h2>
            {{% if error %}}<div class="error">{{{{ error }}}}</div>{{% endif %}}
            <form method="POST">
                <label>Full Name o Alias:</label>
                <input type="text" name="name" required placeholder="Pananglitan: DAD">
                <label>Gmail o Cellphone #:</label>
                <input type="text" name="identifier" required placeholder="email@gmail.com o 09xxxxxxxxx">
                <label>Password:</label>
                <input type="password" name="password" required placeholder="••••••••">
                <button type="submit" class="btn btn-success">Padayon (Kuhaa ang Code)</button>
            </form>
            <a href="/" class="btn btn-primary" style="margin-top: 10px; text-align:center;">Naa naay Account? Login</a>
        </div></div>
    </body></html>
    ''', error=error)

@app.route('/verify', methods=['GET', 'POST'])
def verify_code():
    error = None
    identifier = session.get('verify_id')
    debug_code = session.get('debug_code')
    if not identifier:
        return redirect(url_for('signup'))
    if request.method == 'POST':
        entered_code = request.form.get('code')
        temp_users = load_data(TEMP_USERS_FILE)
        user_record = next((u for u in temp_users if u.get('identifier') == identifier and u.get('code') == entered_code), None)
        if user_record:
            users = load_data(USERS_FILE)
            users.append({'name': user_record['name'], 'identifier': user_record['identifier'], 'password': user_record['password']})
            save_data(USERS_FILE, users)
            temp_users = [u for u in temp_users if u.get('identifier') != identifier]
            save_data(TEMP_USERS_FILE, temp_users)
            session.pop('verify_id', None)
            session.pop('debug_code', None)
            return redirect(url_for('login'))
        else:
            error = "Mali ang gi-type nga Verification Code!"
    return render_template_string(f'''
    <!DOCTYPE html>
    <html><head><title>Verify Code - Gbook</title>{base_style}</head>
    <body>
        <div class="auth-wrapper"><div class="auth-card">
            <h2>📖 Security Check</h2>
            <p style="font-size: 13px; color: #64748b; text-align:center;">Gi-send namo ang code sa: <br><b>{{{{ identifier }}}}</b></p>
            
            <div style="background: #e0f2fe; border: 2px dashed #38bdf8; padding: 15px; border-radius: 8px; margin-bottom: 20px; text-align: center; color: #0369a1;">
                🧪 <b>Code para sa pag-test:</b> <br>
                <span style="font-size: 24px; font-weight: 800; letter-spacing: 3px; color: #1d4ed8;">{{{{ debug_code }}}}</span>
            </div>

            {{% if error %}}<div class="error">{{{{ error }}}}</div>{{% endif %}}
            <form method="POST">
                <label>I-enter ang 6-Digit Code:</label>
                <input type="text" name="code" required placeholder="123456" maxlength="6" style="text-align: center; font-size: 18px; letter-spacing: 3px;">
                <button type="submit" class="btn btn-primary">Verify & Complete</button>
            </form>
        </div></div>
    </body></html>
    ''', error=error, identifier=identifier, debug_code=debug_code)

@app.route('/chat', methods=['GET', 'POST'])
def chat_room():
    if 'user_name' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        message = request.form.get('message', '')
        if message.strip():
            messages = load_data(MSG_FILE)
            initial = session['user_name'][0].upper()
            current_time = datetime.now().strftime("%b %d, %Y - %I:%M %p")
            messages.insert(0, {'name': session['user_name'], 'initial': initial, 'message': message, 'time': current_time})
            save_data(MSG_FILE, messages)
        return redirect(url_for('chat_room'))
    messages = load_data(MSG_FILE)
    return render_template_string(f'''
    <!DOCTYPE html>
    <html><head><title>Gbook - Dashboard</title>{base_style}</head>
    <body>
        <navbar><div class="brand">📖 Gbook</div>
        <div style="display: flex; align-items: center; gap: 15px;">
            <span style="font-size: 14px; font-weight: 600;">Hi, <b>{{session['user_name']}}</b> 👋</span>
            <a href="/logout" class="btn-danger">Logout</a>
        </div></navbar>
        <div class="dashboard-container">
            <div class="sidebar"><div class="ad-widget">
                <h4>Sponsored Ad</h4>
                <div class="ad-box-content"><b>AdSense Space</b></div>
            </div></div>
            <div class="feed-main">
                <div class="post-box-card">
                    <form method="POST">
                        <textarea name="message" rows="3" placeholder="Unsay naa sa imong hunahuna, {{session['user_name']}}?..." required></textarea>
                        <button type="submit" class="btn btn-primary" style="width: auto; padding: 10px 24px; float: right;">I-post</button>
                        <div style="clear: both;"></div>
                    </form>
                </div>
                <h3>Community Feed</h3>
                <div class="msg-stream">
                    {{% for m in messages %}}
                        <div class="msg-card">
                            <div class="avatar">{{{{ m.initial }}}}</div>
                            <div class="msg-body">
                                <div class="msg-header"><span class="msg-name">{{{{ m.name }}}}</span><span class="msg-time">{{{{ m.time }}}}</span></div>
                                <p class="msg-text">{{{{ m.message }}}}</p>
                            </div>
                        </div>
                    {{% else %}}
                        <div style="background: #ffffff; border: 1px dashed #cbd5e1; border-radius: 12px; padding: 40px; text-align: center; color: #94a3b8;">
                            <p style="margin: 0; font-size: 14px;">Wala pa'y mga post o mensahe sa Gbook.</p>
                        </div>
                    {{% endfor %}}
                </div>
            </div>
            <div class="sidebar"><div class="ad-widget">
                <h4>Promoted</h4>
                <div class="ad-box-content"><b>Local Business</b></div>
            </div></div>
        </div>
    </body></html>
    ''', messages=messages)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)