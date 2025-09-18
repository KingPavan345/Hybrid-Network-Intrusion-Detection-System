import pyshark
from flask import Blueprint, render_template, request, flash, redirect, url_for, session
from scapy.all import sniff, wrpcap
import os
import logging
from logging.handlers import RotatingFileHandler
import pandas as pd
import numpy as np
import subprocess
import joblib
from sklearn.preprocessing import StandardScaler

from database import connect_to_db

# Set up logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
traffic_routes = Blueprint('traffic', __name__)


log_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
log_file = 'cicflowmeter.log'
log_handler = RotatingFileHandler(log_file, maxBytes=1024 * 1024 * 5, backupCount=5)
log_handler.setFormatter(log_formatter)
log_handler.setLevel(logging.DEBUG)

logger = logging.getLogger('cicflowmeter')
logger.setLevel(logging.DEBUG)
logger.addHandler(log_handler)
def capture_and_save(interface='Wi-Fi', timeout=10, output_file="output.pcap"):
    logging.info(f"Starting packet capture on interface {interface} for {timeout} seconds")
    try:
        packets = sniff(iface=interface, timeout=timeout)
        logging.info(f"Packet capture completed. {len(packets)} packets captured.")

        script_dir = os.path.dirname(os.path.abspath(__file__))
        output_path = os.path.join(script_dir, output_file)

        wrpcap(output_path, packets)
        logging.info(f"PCAP file saved as {output_path}")
        return True
    except Exception as e:
        logging.error(f"Error during packet capture or saving: {str(e)}")
        return False

@traffic_routes.route('/capture_traffic', methods=['GET', 'POST'])
def capture_traffic():
    logger.info("Accessed capture_traffic route")
    if request.method == 'POST':
        interface = request.form.get('interface')
        timeout = int(request.form.get('timeout'))
        logger.info(f"Attempting to capture traffic on {interface} for {timeout} seconds")

        if capture_and_save(interface=interface, timeout=timeout):
            logger.info("Packet capture completed successfully")
            flash('Packet capture completed successfully!', 'success')
        else:
            logger.error("Failed to capture packets")
            flash('Failed to capture packets.', 'danger')

    return render_template('capture_traffic.html')

@traffic_routes.route('/process_analysis', methods=['POST'])
def process_analysis():
    logger.info("Accessed process_analysis route")
    command = [r'E:\HNIDS-Flask-copy\CICFlowmeter\CICFlowmeter\bin\CICFlowMeter.bat']
    working_directory = r'E:\HNIDS-Flask-copy\CICFlowmeter\CICFlowmeter\bin'

    try:
        logger.info("Attempting to run CICFlowMeter")
        subprocess.Popen(command, cwd=working_directory)
        logger.info("CICFlowMeter started successfully")
        flash('CICFlowMeter is running. Please select your PCAP file in the interface.', 'success')
    except FileNotFoundError:
        logger.error("CICFlowMeter.bat not found")
        flash('CICFlowMeter.bat not found. Please check the path.', 'danger')
    except Exception as e:
        logger.error(f"Failed to run CICFlowMeter: {str(e)}")
        flash(f'Failed to run CICFlowMeter: {str(e)}', 'danger')

    return redirect(url_for('traffic.analyze'))

@traffic_routes.route('/run_model', methods=['GET', 'POST'])
def run_model():
    logger.info("Accessed run_model route")
    if request.method == 'POST':
        if 'file' not in request.files:
            logger.warning("No file part in the request")
            flash('No file part', 'danger')
            return redirect(url_for('traffic.run_model'))

        file = request.files['file']

        if file.filename == '':
            logger.warning("No selected file")
            flash('No selected file', 'danger')
            return redirect(url_for('traffic.run_model'))

        if file and file.filename.endswith('.csv'):
            filepath = os.path.join('temp', file.filename)
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            file.save(filepath)
            logger.info(f"File saved: {filepath}")

            try:
                df = pd.read_csv(filepath)
                columns_to_drop = ['Flow ID', 'Src IP', 'Src Port', 'Dst IP', 'Protocol', 'Timestamp']
                df = df.drop(columns=columns_to_drop, errors='ignore')
                df = df.replace([np.inf, -np.inf], np.nan)
                df = df.dropna()

                rows_after_nan = df.shape[0]

                for col in df.columns:
                    if df[col].dtype == 'object' and col != 'Label':
                        df[col] = pd.to_numeric(df[col], errors='coerce')

                # Loading the scaler and model from the relevant path
                scaler = joblib.load(r'E:\HNIDS-Flask-copy\Final-Model-Files\min_max_scaler_latest.joblib')
                model = joblib.load(r'E:\HNIDS-Flask-copy\Final-Model-Files\Trained_rf_model_with_balancing.joblib')

                features = df.drop('Label', axis=1)
                scaled_features = scaler.transform(features)
                predictions = model.predict(scaled_features)
                predictions = predictions.tolist() if isinstance(predictions, np.ndarray) else list(predictions)

                results = {
                    'rows_after_nan': rows_after_nan,
                    'columns': df.columns.tolist(),
                    'data': df.head(10).to_dict('records'),  # First 10 rows for display
                    'predictions': predictions[:10]  # First 10 predictions
                }
                logger.info("File processed successfully")
                return render_template('model_results.html', results=results)

            except Exception as e:
                logger.error(f"Error processing file: {str(e)}")
                flash(f'Error processing file: {str(e)}', 'danger')
                return redirect(url_for('traffic.run_model'))

        else:
            logger.warning("Invalid file type uploaded")
            flash('Invalid file type. Please upload a CSV file.', 'danger')
            return redirect(url_for('traffic.run_model'))

    return render_template('run_model.html')

@traffic_routes.route('/view_logs')
def view_logs():
    logger.info("Accessed view_logs route")
    try:
        with open('cicflowmeter.log', 'r') as log_file:
            logs = log_file.read()
        return render_template('view_logs.html', logs=logs)
    except Exception as e:
        logger.error(f"Error reading log file: {str(e)}")
        flash('Error reading log file', 'danger')
        return redirect(url_for('user_routes.dashboard'))

@traffic_routes.route('/admin_dashboard')
def admin_dashboard():
    # Ensure the user is an admin
    if session.get('role') != 'SystemAdmin':
        flash('Access denied: You do not have permission to view this page.', 'danger')
        return redirect(url_for('user_routes.dashboard'))  # Redirect to user dashboard or login

    return render_template('system_admin_dashboard.html')


@traffic_routes.route('/report', methods=['GET', 'POST'])
def report():
    if request.method == 'POST':
        report_text = request.form.get('report')
        user_id = session['User']
        Unique_id = session['id']

        if not report_text:
            flash('Report text cannot be empty!', 'danger')
            return redirect(url_for('traffic.report'))

        try:
            conn = connect_to_db()  # Function to connect to your database
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO Reports (user_id, report_text) VALUES (%s, %s)",
                (Unique_id, report_text)
            )
            conn.commit()

            flash('Report submitted successfully!', 'success')
            logger.info(f"User {user_id} reported suspicious activity: {report_text}")
        except Exception as e:
            flash(f'Error submitting report: {str(e)}', 'danger')
            logger.error(f"Error submitting report by user {user_id}: {str(e)}")
        finally:
            cursor.close()
            conn.close()

        return redirect(url_for('user_routes.dashboard'))

    return render_template('report.html')

@traffic_routes.route('/view_reports')
def view_reports():
    try:
        conn = connect_to_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT R.id, U.Username, R.report_text, R.timestamp FROM Reports R JOIN Users U ON R.user_id = U.id ORDER BY R.timestamp DESC")
        reports = cursor.fetchall()

        return render_template('view_reports.html', reports=reports)
    except Exception as e:
        flash(f'Error retrieving reports: {str(e)}', 'danger')
        return redirect(url_for('traffic.admin_dashboard'))  # Redirect back to admin dashboard
    finally:
        cursor.close()
        conn.close()

@traffic_routes.route('/upload_csv', methods=['GET', 'POST'])
def upload_csv():
    if request.method == 'POST':
        # Check if a file is part of the request
        if 'file' not in request.files:
            flash('No file part', 'danger')
            return redirect(request.url)

        file = request.files['file']

        if file.filename == '':
            flash('No selected file', 'danger')
            return redirect(request.url)

        if file and allowed_file(file.filename):
            try:
                df = pd.read_csv(file)
                return render_template('view_csv.html', tables=[df.to_html(classes='data')], titles=df.columns.values)
            except Exception as e:
                flash(f'Error loading CSV file: {str(e)}', 'danger')
                return redirect(url_for('user_routes.dashboard'))

    return render_template('upload_csv.html')

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'csv'}

@traffic_routes.route('/analyze')
def analyze():
    return render_template('analyze_traffic.html')