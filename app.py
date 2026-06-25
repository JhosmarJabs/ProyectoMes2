import os
# trigger reload 2
import pandas as pd
import numpy as np
import joblib
from flask import Flask, request, render_template, jsonify

app = Flask(__name__)

# Cargar el pipeline guardado
model_path = 'best_model_pipeline.joblib'
if not os.path.exists(model_path):
    model_path = 'render_deploy/best_model_pipeline.joblib'

pipeline = joblib.load(model_path)


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', prediction=None, error=None)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        item_weight_raw = request.form.get('item_weight')
        item_fat_raw = request.form.get('item_fat_content')
        item_visibility_raw = request.form.get('item_visibility')
        item_type_raw = request.form.get('item_type')
        item_mrp_raw = request.form.get('item_mrp')
        
        outlet_id_raw = request.form.get('outlet_identifier')
        outlet_year_raw = request.form.get('outlet_establishment_year')
        outlet_size_raw = request.form.get('outlet_size')
        outlet_loc_raw = request.form.get('outlet_location_type')
        outlet_type_raw = request.form.get('outlet_type')
        
        if not all([item_weight_raw, item_fat_raw, item_visibility_raw, item_type_raw, item_mrp_raw,
                    outlet_id_raw, outlet_year_raw, outlet_size_raw, outlet_loc_raw, outlet_type_raw]):
            raise ValueError("Todos los campos son obligatorios y deben completarse.")
            
        item_weight = float(item_weight_raw)
        item_visibility = float(item_visibility_raw)
        item_mrp = float(item_mrp_raw)
        outlet_year = int(outlet_year_raw)
        
        if item_weight < 0 or item_visibility < 0 or item_mrp < 0 or outlet_year < 1900:
            raise ValueError("Por favor, introduce valores numéricos coherentes y mayores a cero.")
            
        data = {
            'Item_Weight': [item_weight],
            'Item_Fat_Content': [item_fat_raw],
            'Item_Visibility': [item_visibility],
            'Item_Type': [item_type_raw],
            'Item_MRP': [item_mrp],
            'Outlet_Identifier': [outlet_id_raw],
            'Outlet_Establishment_Year': [outlet_year],
            'Outlet_Size': [outlet_size_raw],
            'Outlet_Location_Type': [outlet_loc_raw],
            'Outlet_Type': [outlet_type_raw]
        }
        
        df_input = pd.DataFrame(data)
        
        prediction_val = pipeline.predict(df_input)[0]
        prediction_val = max(0, prediction_val)
        
        prediction_text = f"${prediction_val:,.2f} USD"
        
        return render_template('index.html', 
                               prediction=prediction_text, 
                               error=None,
                               form_values=request.form)
                               
    except Exception as e:
        return render_template('index.html', 
                               prediction=None, 
                               error=str(e),
                               form_values=request.form)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
