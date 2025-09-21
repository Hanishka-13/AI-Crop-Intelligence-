import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, mean_squared_error
import joblib
import os

class CropDiseaseModel:
    """CNN-like classifier for crop disease detection"""
    
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.label_encoder = LabelEncoder()
        self.is_trained = False
    
    def train(self, X, y):
        """Train the disease classification model"""
        y_encoded = self.label_encoder.fit_transform(y)
        X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)
        
        self.model.fit(X_train, y_train)
        
        # Calculate accuracy
        y_pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        self.is_trained = True
        return accuracy
    
    def predict(self, image_features):
        """Predict disease from image features"""
        if not self.is_trained:
            # Generate synthetic training data
            self._generate_synthetic_data()
        
        prediction = self.model.predict([image_features])[0]
        probability = self.model.predict_proba([image_features])[0]
        
        disease_name = self.label_encoder.inverse_transform([prediction])[0]
        confidence = max(probability) * 100
        
        return disease_name, confidence
    
    def _generate_synthetic_data(self):
        """Generate synthetic training data for demonstration"""
        np.random.seed(42)
        
        # Simulate image features (color histograms, texture features, etc.)
        diseases = ['Healthy', 'Leaf Spot', 'Bacterial Blight', 'Rust', 'Powdery Mildew']
        n_samples = 1000
        n_features = 50  # Simulated extracted features
        
        X = np.random.rand(n_samples, n_features)
        y = np.random.choice(diseases, n_samples)
        
        # Add some pattern to make diseases distinguishable
        for i, disease in enumerate(diseases):
            disease_indices = np.where(y == disease)[0]
            X[disease_indices] += i * 0.2  # Shift features for each disease
        
        self.train(X, y)

class YieldPredictionModel:
    """Regression model for yield forecasting"""
    
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
        self.feature_names = []
    
    def train(self, X, y, feature_names=None):
        """Train the yield prediction model"""
        X_scaled = self.scaler.fit_transform(X)
        X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
        
        self.model.fit(X_train, y_train)
        
        # Calculate RMSE
        y_pred = self.model.predict(X_test)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        
        self.is_trained = True
        self.feature_names = feature_names or [f"feature_{i}" for i in range(X.shape[1])]
        
        return rmse
    
    def predict(self, features):
        """Predict yield from input features"""
        if not self.is_trained:
            self._generate_synthetic_data()
        
        features_scaled = self.scaler.transform([features])
        prediction = self.model.predict(features_scaled)[0]
        
        # Get feature importance
        importance = dict(zip(self.feature_names, self.model.feature_importances_))
        
        return prediction, importance
    
    def _generate_synthetic_data(self):
        """Generate synthetic training data"""
        np.random.seed(42)
        
        n_samples = 1000
        
        # Features: temperature, rainfall, soil_fertility, fertilizer_usage, etc.
        temperature = np.random.normal(25, 5, n_samples)
        rainfall = np.random.normal(800, 200, n_samples)
        soil_fertility = np.random.uniform(1, 10, n_samples)
        fertilizer_usage = np.random.uniform(50, 300, n_samples)
        pest_control = np.random.uniform(1, 10, n_samples)
        irrigation = np.random.uniform(0, 1, n_samples)
        
        X = np.column_stack([temperature, rainfall, soil_fertility, fertilizer_usage, pest_control, irrigation])
        
        # Generate yield based on features with some noise
        yield_base = (
            temperature * 0.1 +
            rainfall * 0.003 +
            soil_fertility * 0.5 +
            fertilizer_usage * 0.01 +
            pest_control * 0.3 +
            irrigation * 2
        )
        
        # Add some realistic constraints and noise
        y = np.maximum(1, yield_base + np.random.normal(0, 1, n_samples))
        
        feature_names = ['temperature', 'rainfall', 'soil_fertility', 'fertilizer_usage', 'pest_control', 'irrigation']
        self.train(X, y, feature_names)

class PricePredictionModel:
    """Time series model for price forecasting"""
    
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def train(self, X, y):
        """Train the price prediction model"""
        X_scaled = self.scaler.fit_transform(X)
        X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
        
        self.model.fit(X_train, y_train)
        
        # Calculate RMSE
        y_pred = self.model.predict(X_test)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        
        self.is_trained = True
        return rmse
    
    def predict(self, market_features):
        """Predict price from market features"""
        if not self.is_trained:
            self._generate_synthetic_data()
        
        features_scaled = self.scaler.transform([market_features])
        prediction = self.model.predict(features_scaled)[0]
        
        return prediction
    
    def _generate_synthetic_data(self):
        """Generate synthetic price data"""
        np.random.seed(42)
        
        n_samples = 1000
        
        # Features: supply, demand, fuel_price, export_demand, season, etc.
        supply_level = np.random.uniform(0.5, 2.0, n_samples)  # Relative to normal
        demand_level = np.random.uniform(0.8, 1.5, n_samples)
        fuel_price = np.random.normal(100, 20, n_samples)
        export_demand = np.random.uniform(0.5, 2.0, n_samples)
        inflation = np.random.uniform(2, 8, n_samples)
        seasonal_factor = np.random.uniform(0.9, 1.1, n_samples)
        
        X = np.column_stack([supply_level, demand_level, fuel_price, export_demand, inflation, seasonal_factor])
        
        # Generate price based on economic factors
        base_price = 100  # Base price
        y = base_price * (demand_level / supply_level) * (1 + inflation/100) * seasonal_factor
        y += np.random.normal(0, 10, n_samples)  # Add noise
        
        self.train(X, y)

class GrowthStageModel:
    """Model for predicting crop growth stages"""
    
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.label_encoder = LabelEncoder()
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def train(self, X, y):
        """Train the growth stage model"""
        X_scaled = self.scaler.fit_transform(X)
        y_encoded = self.label_encoder.fit_transform(y)
        
        X_train, X_test, y_train, y_test = train_test_split(X_scaled, y_encoded, test_size=0.2, random_state=42)
        
        self.model.fit(X_train, y_train)
        
        # Calculate accuracy
        y_pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        self.is_trained = True
        return accuracy
    
    def predict(self, growth_features):
        """Predict growth stage from features"""
        if not self.is_trained:
            self._generate_synthetic_data()
        
        features_scaled = self.scaler.transform([growth_features])
        prediction = self.model.predict(features_scaled)[0]
        probability = self.model.predict_proba(features_scaled)[0]
        
        stage = self.label_encoder.inverse_transform([prediction])[0]
        confidence = max(probability) * 100
        
        return stage, confidence
    
    def _generate_synthetic_data(self):
        """Generate synthetic growth stage data"""
        np.random.seed(42)
        
        stages = ['Germination', 'Seedling', 'Vegetative', 'Flowering', 'Fruit Development', 'Maturity']
        n_samples = 1000
        
        # Features: days_after_planting, temperature, moisture, NDVI, etc.
        days_after_planting = np.random.uniform(0, 120, n_samples)
        temperature = np.random.normal(25, 5, n_samples)
        soil_moisture = np.random.uniform(30, 80, n_samples)
        ndvi = np.random.uniform(0.2, 0.8, n_samples)
        plant_height = np.random.uniform(10, 150, n_samples)
        
        X = np.column_stack([days_after_planting, temperature, soil_moisture, ndvi, plant_height])
        
        # Assign stages based on days after planting (primary factor)
        y = []
        for days in days_after_planting:
            if days < 10:
                y.append('Germination')
            elif days < 30:
                y.append('Seedling')
            elif days < 60:
                y.append('Vegetative')
            elif days < 80:
                y.append('Flowering')
            elif days < 100:
                y.append('Fruit Development')
            else:
                y.append('Maturity')
        
        self.train(X, y)

class ClimateImpactModel:
    """Model for simulating climate impact on crops"""
    
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def train(self, X, y):
        """Train the climate impact model"""
        X_scaled = self.scaler.fit_transform(X)
        X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
        
        self.model.fit(X_train, y_train)
        
        # Calculate RMSE
        y_pred = self.model.predict(X_test)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        
        self.is_trained = True
        return rmse
    
    def predict(self, climate_features):
        """Predict yield change from climate features"""
        if not self.is_trained:
            self._generate_synthetic_data()
        
        features_scaled = self.scaler.transform([climate_features])
        yield_change = self.model.predict(features_scaled)[0]
        
        return yield_change
    
    def _generate_synthetic_data(self):
        """Generate synthetic climate impact data"""
        np.random.seed(42)
        
        n_samples = 1000
        
        # Features: temp_change, rainfall_change, co2_level, extreme_events
        temp_change = np.random.uniform(-2, 5, n_samples)
        rainfall_change = np.random.uniform(-50, 50, n_samples)  # Percentage change
        co2_level = np.random.uniform(350, 600, n_samples)
        extreme_events = np.random.uniform(1, 10, n_samples)
        
        X = np.column_stack([temp_change, rainfall_change, co2_level, extreme_events])
        
        # Calculate yield impact based on climate factors
        baseline_co2 = 415
        co2_benefit = (co2_level - baseline_co2) / baseline_co2 * 0.2  # CO2 fertilization
        
        temp_impact = np.where(temp_change > 2, -temp_change * 5, temp_change * 2)  # Negative after 2°C
        rain_impact = np.where(np.abs(rainfall_change) > 30, -np.abs(rainfall_change) * 0.3, rainfall_change * 0.2)
        extreme_impact = -extreme_events * 3
        
        y = co2_benefit + temp_impact + rain_impact + extreme_impact
        y += np.random.normal(0, 5, n_samples)  # Add noise
        
        self.train(X, y)

def save_model(model, filename):
    """Save a trained model to disk"""
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, f'models/{filename}')

def load_model(filename):
    """Load a trained model from disk"""
    try:
        return joblib.load(f'models/{filename}')
    except FileNotFoundError:
        return None

def extract_image_features(image_array):
    """Extract features from crop disease images"""
    # Simulate feature extraction (in real implementation, use CNN features)
    # Features could include: color histograms, texture features, shape features, etc.
    
    # Color features (RGB means)
    color_features = np.mean(image_array, axis=(0, 1))
    
    # Texture features (simplified)
    gray = np.mean(image_array, axis=2)
    texture_features = [
        np.std(gray),  # Standard deviation as texture measure
        np.mean(np.gradient(gray)[0]),  # Edge information
        np.mean(np.gradient(gray)[1])
    ]
    
    # Shape features (placeholder)
    shape_features = [
        image_array.shape[0] / image_array.shape[1],  # Aspect ratio
        np.sum(gray > np.mean(gray)) / gray.size  # Foreground ratio
    ]
    
    # Combine all features
    features = np.concatenate([color_features, texture_features, shape_features])
    
    # Pad or truncate to fixed size
    if len(features) < 50:
        features = np.pad(features, (0, 50 - len(features)), 'constant')
    else:
        features = features[:50]
    
    return features

def prepare_yield_features(crop_type, area, soil_fertility, temperature, rainfall, fertilizer_usage, irrigation):
    """Prepare features for yield prediction"""
    
    # Encode crop type
    crop_encoding = {
        'Wheat': 1, 'Rice': 2, 'Corn': 3, 'Soybean': 4, 
        'Cotton': 5, 'Tomato': 6, 'Potato': 7
    }
    
    crop_encoded = crop_encoding.get(crop_type, 1)
    
    features = [
        crop_encoded,
        area,
        soil_fertility,
        temperature,
        rainfall,
        fertilizer_usage,
        irrigation
    ]
    
    return features

def prepare_price_features(supply_level, demand_level, fuel_price, export_demand, inflation, seasonal_factor):
    """Prepare features for price prediction"""
    
    features = [
        supply_level,
        demand_level,
        fuel_price,
        export_demand,
        inflation,
        seasonal_factor
    ]
    
    return features

def prepare_growth_features(days_after_planting, temperature, soil_moisture, ndvi, plant_height):
    """Prepare features for growth stage prediction"""
    
    features = [
        days_after_planting,
        temperature,
        soil_moisture,
        ndvi,
        plant_height
    ]
    
    return features

def prepare_climate_features(temp_change, rainfall_change, co2_level, extreme_events):
    """Prepare features for climate impact prediction"""
    
    features = [
        temp_change,
        rainfall_change,
        co2_level,
        extreme_events
    ]
    
    return features

# Initialize global models
disease_model = CropDiseaseModel()
yield_model = YieldPredictionModel()
price_model = PricePredictionModel()
growth_model = GrowthStageModel()
climate_model = ClimateImpactModel()
