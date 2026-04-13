from flask import Flask, render_template, request
from datetime import datetime
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="bincom_test"
    )

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/polling_unit', methods=['GET', 'POST'])
def polling_unit():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT uniqueid, polling_unit_name FROM polling_unit LIMIT 100")
    polling_units = cursor.fetchall()

    results = None

    if request.method == 'POST':
        pu_id = request.form.get('polling_unit')
        query = """
        SELECT party_abbreviation, party_score
        FROM announced_pu_results
        WHERE polling_unit_uniqueid = %s
        """
        cursor.execute(query, (pu_id,))
        results = cursor.fetchall()

    conn.close()
    return render_template('polling_unit.html', polling_units=polling_units, results=results)

@app.route('/lga_results', methods=['GET', 'POST'])
def lga_results():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT lga_id, lga_name FROM lga ORDER BY lga_name")
    lgas = cursor.fetchall()

    results = None

    if request.method == 'POST':
        lga_id = request.form.get('lga_id')
        query = """
        SELECT apr.party_abbreviation, SUM(apr.party_score) AS total_score
        FROM announced_pu_results apr
        JOIN polling_unit pu ON apr.polling_unit_uniqueid = pu.uniqueid
        WHERE pu.lga_id = %s
        GROUP BY apr.party_abbreviation
        ORDER BY apr.party_abbreviation
        """
        cursor.execute(query, (lga_id,))
        results = cursor.fetchall()

    conn.close()
    return render_template('lga_results.html', lgas=lgas, results=results)

@app.route('/add_results', methods=['GET', 'POST'])
def add_results():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT uniqueid, polling_unit_name
        FROM polling_unit
        WHERE polling_unit_name IS NOT NULL
        ORDER BY polling_unit_name
    """)
    polling_units = cursor.fetchall()

    parties = ['PDP', 'DPP', 'ACN', 'PPA', 'CDC', 'JP', 'ANPP', 'LABO', 'CPP']
    message = None

    if request.method == 'POST':
        polling_unit_id = request.form.get('polling_unit_id')

        for party in parties:
            score = request.form.get(party)
            if score and score.strip() != "":
                cursor.execute("""
                    INSERT INTO announced_pu_results
                    (polling_unit_uniqueid, party_abbreviation, party_score, entered_by_user, date_entered, user_ip_address)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (
                    polling_unit_id,
                    party,
                    int(score),
                    'Emmanuel',
                    datetime.now(),
                    request.remote_addr
                ))

        conn.commit()
        message = "Results added successfully."

    conn.close()
    return render_template('add_results.html', polling_units=polling_units, parties=parties, message=message)

if __name__ == '__main__':
    app.run(debug=True)