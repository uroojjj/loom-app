import os
import psycopg
from flask import Flask, render_template

# Create an instance of the Flask application
app = Flask(__name__)

# --- Database Connection (New and Improved Method) ---
def get_db_connection():
    # --- FILL IN YOUR DETAILS HERE ---
    # 1. Get this from your Supabase Dashboard -> Database -> Host
    DB_HOST = "db.bkxejdrznehppntwaqva.supabase.co" 

    # 2. This is usually 'postgres'
    DB_NAME = "postgres"

    # 3. This is also usually 'postgres'
    DB_USER = "postgres"

    # 4. This is the password you created for your project
    DB_PASSWORD = "Viv@ce23733*"
    # -----------------------------------

    conn = psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    return conn


# --- Routes ---
@app.route('/')
def index():
    # 1. First, we open a connection to the database.
    conn = get_db_connection()
    # 2. Then, we get a "cursor" object to work with.
    cur = conn.cursor()
    
    # 3. -> THIS IS THE EXACT SPOT FOR THE LINE.
    #    It goes AFTER you have the connection and the cursor.
    #    This is where you tell the database what you want to do.
    cur.execute('SELECT * FROM "looms" ORDER BY loom_id;')
    
    # 4. After executing, you fetch the results that the database sent back.
    looms = cur.fetchall()
    
    # 5. Finally, you close everything to free up resources.
    cur.close()
    conn.close()
    
    # 6. And you send the data you fetched to your HTML page.
    return render_template('index.html', looms=looms)

# This block runs the app when you execute the python file
if __name__ == '__main__':
  app.run(debug=True)
  