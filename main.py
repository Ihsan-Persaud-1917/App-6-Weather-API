from flask import Flask, render_template
import pandas as pd
import numpy as np

app = Flask(__name__)

stations = pd.read_csv('data/stations.txt', skiprows=17)
stations = stations[['STAID', 'STANAME                                 ']]

@app.route('/')
def home():

    return render_template('home.html', data=stations.to_html())


@app.route('/api/v1/<station>/<date>/')
def about(station, date):
    df = pd.read_csv(f"data/TG_STAID{station.zfill(6)}.txt", skiprows=20, parse_dates=['    DATE'])

    entered_date = pd.to_datetime(f"{date}", format='%Y-%m-%d')

    df['TG0'] = df['   TG'].mask(df['   TG']==-9999, np.nan)
    df['TG'] = df['TG0'] / 10
    df['Fahrenheit'] = df['TG'] * (9/5) + 32

    filtered_data = df[df['    DATE'] == entered_date]
    # do this for when you get a data frame with multiple rows
    # reply = []
    # for index, entry in filtered_date.iterrows():
    #     reply.append({
    #         "date": entry['    DATE'].strftime('%Y%m%d'),
    #         "temperature": entry['   TG']
    #     })
    # return reply
    
    # do this for when you get a data frame with only one row
    filtered_date = filtered_data['    DATE'].squeeze().strftime('%Y-%m-%d')
    temperature = filtered_data['TG'].squeeze()
    freedom_units = filtered_data['Fahrenheit'].squeeze()
    return {
        'station': station,
        'date': filtered_date,
        'temperature': temperature,
        'freedom_units': freedom_units
    }

@app.route('/api/v1/<station>/')
def all_data(station):
    df = pd.read_csv(f"data/TG_STAID{station.zfill(6)}.txt", skiprows=20, parse_dates=['    DATE'])
    result = df.to_dict(orient='records')
    return result
    
@app.route('/api/v1/yearly/<station>/<year>/')
def year_data(station, year):
    df = pd.read_csv(f"data/TG_STAID{station.zfill(6)}.txt", skiprows=20)
    df['    DATE'] = df['    DATE'].astype(str)
    year_data = df[df['    DATE'].str.startswith(str(year))].to_dict(orient='records')

    return year_data
    

if __name__ == '__main__':
    app.run(debug=True)
    
