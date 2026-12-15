"""
Unit tests for the house price linear regression API (stdlib unittest).

Run from the project root:
    python -m unittest discover -s tests -v

The code module lives in code/linear-regression-api.py (hyphens in the
filename, so it is loaded via importlib instead of a plain import).
"""

import importlib.util
import json
import math
import os
import threading
import unittest
from http.client import HTTPConnection

_CODE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")
_MODULE_PATH = os.path.join(_CODE_DIR, "linear-regression-api.py")

spec = importlib.util.spec_from_file_location("linear_regression_api", _MODULE_PATH)
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)


class TestDataGeneration(unittest.TestCase):
    def test_dataset_shape(self):
        x, y = app.generate_housing_data(n=500, seed=7)
        self.assertEqual(len(x), 500)
        self.assertEqual(len(y), 500)
        for row in x:
            self.assertEqual(len(row), len(app.FEATURE_NAMES))

    def test_deterministic_seed(self):
        x1, y1 = app.generate_housing_data(n=200, seed=42)
        x2, y2 = app.generate_housing_data(n=200, seed=42)
        self.assertEqual(x1, x2)
        self.assertEqual(y1, y2)

    def test_split_ratio(self):
        x, y = app.generate_housing_data(n=1000, seed=42)
        x_train, y_train, x_test, y_test = app.train_test_split(x, y, test_size=0.2, seed=1)
        self.assertEqual(len(x_train), 800)
        self.assertEqual(len(x_test), 200)
        self.assertEqual(len(x_train), len(y_train))
        self.assertEqual(len(x_test), len(y_test))

    def test_split_rejects_bad_ratio(self):
        x, y = app.generate_housing_data(n=100, seed=1)
        with self.assertRaises(ValueError):
            app.train_test_split(x, y, test_size=1.5, seed=1)

    def test_standardize_zero_mean_unit_variance(self):
        x, _ = app.generate_housing_data(n=500, seed=3)
        x_s, means, stds = app.standardize(x)
        self.assertEqual(len(means), len(app.FEATURE_NAMES))
        self.assertEqual(len(stds), len(app.FEATURE_NAMES))
        for col in zip(*x_s):
            mean = sum(col) / len(col)
            variance = sum((v - mean) ** 2 for v in col) / len(col)
            self.assertAlmostEqual(mean, 0.0, places=9)
            self.assertAlmostEqual(variance, 1.0, places=1)


class TestModelFit(unittest.TestCase):
    def setUp(self):
        x, y = app.generate_housing_data(n=800, seed=42)
        x_train, y_train, x_test, y_test = app.train_test_split(x, y, 0.2, 42)
        self.x_train_s, self.means, self.stds = app.standardize(x_train)
        self.x_test_s, _, _ = app.standardize(x_test, self.means, self.stds)
        self.y_train = y_train
        self.y_test = y_test

    def test_gd_loss_decreases(self):
        _, history = app.fit_gradient_descent(self.x_train_s, self.y_train, learning_rate=0.1, epochs=500)
        self.assertLess(history[-1], history[0])
        self.assertTrue(all(b <= a + 1e-6 for a, b in zip(history, history[1:])))

    def test_gd_converges_to_closed_form(self):
        w_cf = app.fit_closed_form(self.x_train_s, self.y_train)
        w_gd, _ = app.fit_gradient_descent(self.x_train_s, self.y_train, learning_rate=0.1, epochs=2000)
        self.assertEqual(len(w_cf), len(app.FEATURE_NAMES) + 1)
        self.assertEqual(len(w_gd), len(w_cf))
        for a, b in zip(w_cf, w_gd):
            self.assertAlmostEqual(a, b, delta=0.05)

    def test_gradient_descent_runs_on_scaled_data(self):
        weights, history = app.fit_gradient_descent(self.x_train_s, self.y_train, learning_rate=0.1, epochs=2000)
        self.assertEqual(len(weights), len(app.FEATURE_NAMES) + 1)
        self.assertTrue(all(math.isfinite(w) for w in weights))
        self.assertTrue(all(math.isfinite(loss) for loss in history))

    def test_rmse_within_noise_band(self):
        weights = app.fit_closed_form(self.x_train_s, self.y_train)
        pred = app.predict(self.x_test_s, weights)
        score = app.rmse(self.y_test, pred)
        self.assertLess(score, 3.0 * app.NOISE_STD)
        self.assertGreater(score, 0.0)


class TestPrediction(unittest.TestCase):
    def test_exact_recovery_on_noiseless_data(self):
        x, _ = app.generate_housing_data(n=300, seed=5)
        y = [app.TRUE_INTERCEPT + sum(w * v for w, v in zip(app.TRUE_WEIGHTS, row)) for row in x]
        weights = [app.TRUE_INTERCEPT] + list(app.TRUE_WEIGHTS)
        pred = app.predict(x, weights)
        self.assertAlmostEqual(app.rmse(y, pred), 0.0, places=6)

    def test_predict_returns_one_value_per_row(self):
        x, y = app.generate_housing_data(n=100, seed=1)
        x_s, means, stds = app.standardize(x)
        weights = app.fit_closed_form(x_s, y)
        pred = app.predict(x_s, weights)
        self.assertEqual(len(pred), 100)
        self.assertTrue(all(isinstance(p, float) for p in pred))

    def test_rmse_raises_on_length_mismatch(self):
        with self.assertRaises(ValueError):
            app.rmse([1.0, 2.0], [1.0])


class TestAPIHandler(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        x, y = app.generate_housing_data(n=400, seed=42)
        x_s, means, stds = app.standardize(x)
        weights = app.fit_closed_form(x_s, y)
        cls.model_state = app.ModelState(weights, means, stds, app.FEATURE_NAMES, 400)
        cls.server = app.ModelServer(("127.0.0.1", 0), app.HousingAPIHandler, cls.model_state)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.port = cls.server.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)

    def _get(self, path):
        conn = HTTPConnection("127.0.0.1", self.port, timeout=5)
        conn.request("GET", path)
        response = conn.getresponse()
        body = json.loads(response.read().decode("utf-8"))
        conn.close()
        return response.status, body

    def test_health_response_format(self):
        status, body = self._get("/health")
        self.assertEqual(status, 200)
        self.assertEqual(body["status"], "ok")
        self.assertEqual(body["model"], "linear-regression")
        self.assertTrue(body["ready"])
        self.assertEqual(body["samples"], 400)
        self.assertEqual(body["features"], app.FEATURE_NAMES)

    def test_predict_response_format(self):
        status, body = self._get("/predict?features=1500,3,2,10,8")
        self.assertEqual(status, 200)
        self.assertEqual(body["status"], "ok")
        self.assertIn("prediction", body)
        self.assertIsInstance(body["prediction"], float)
        self.assertEqual(list(body["features"].keys()), app.FEATURE_NAMES)
        self.assertEqual(body["features"]["bedrooms"], 3.0)

    def test_predict_named_parameters(self):
        status, body = self._get("/predict?size_sqft=1500&bedrooms=3&bathrooms=2&age_years=10&location_score=8")
        self.assertEqual(status, 200)
        self.assertEqual(body["status"], "ok")
        self.assertEqual(body["features"]["size_sqft"], 1500.0)
        _, comma_body = self._get("/predict?features=1500,3,2,10,8")
        self.assertEqual(body["prediction"], comma_body["prediction"])

    def test_predict_rejects_wrong_feature_count(self):
        status, body = self._get("/predict?features=1,2,3")
        self.assertEqual(status, 400)
        self.assertEqual(body["status"], "error")

    def test_predict_rejects_non_numeric(self):
        status, body = self._get("/predict?features=abc,3,2,10,8")
        self.assertEqual(status, 400)
        self.assertEqual(body["status"], "error")

    def test_predict_rejects_missing_parameters(self):
        status, body = self._get("/predict?bedrooms=3")
        self.assertEqual(status, 400)
        self.assertEqual(body["status"], "error")

    def test_unknown_route_returns_404(self):
        status, body = self._get("/nope")
        self.assertEqual(status, 404)
        self.assertEqual(body["status"], "error")


if __name__ == "__main__":
    unittest.main()
