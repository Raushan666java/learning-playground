# ML Interview Questions & Answers

## Q1: Explain the bias-variance tradeoff
**A**: Bias is error from overly simplistic assumptions — the model underfits. Variance is error from sensitivity to training data fluctuations — the model overfits. Total error = Bias^2 + Variance + Irreducible Noise. A linear model on nonlinear data has high bias; a deep decision tree has high variance. Use cross-validation to diagnose: high train error = bias problem; high train-test gap = variance problem.

```python
from sklearn.model_selection import cross_val_score
scores = cross_val_score(model, X, y, cv=5, scoring='neg_mse')
print(f"Mean MSE: {-scores.mean():.3f} +/- {scores.std():.3f}")
```

## Q2: How does gradient descent work and what are its variants?
**A**: Gradient descent minimizes a loss function by iteratively moving parameters in the direction of the negative gradient. Learning rate controls step size — too large diverges, too small converges slowly. Batch GD uses the full dataset per step. SGD uses one sample per step (noisy but fast). Mini-batch (e.g., 32-256) balances both. Adam adds momentum (exponential moving average of gradients) and adaptive per-parameter learning rates (via second-moment estimates). In practice: try Adam first, then a well-tuned SGD with momentum to squeeze out better generalization.

```python
# Manual gradient descent step
lr = 0.01
w = w - lr * (2/N) * X.T @ (X @ w - y)   # linear regression
```

## Q3: What is the difference between L1 and L2 regularization?
**A**: L1 (Lasso) adds `lambda * |w|` penalty, driving small weights to exactly zero — producing sparse models and implicit feature selection. L2 (Ridge) adds `lambda * w^2` penalty, shrinking weights toward zero but never exactly. Elastic Net combines both: `L1_ratio` controls the mix. L1 is preferred when you suspect many irrelevant features; L2 when all features contribute. In gradient descent, L1 shrinks with a constant additive term per step while L2 shrinks proportionally to the weight size.

## Q4: Explain decision tree splitting criteria
**A**: Gini impurity = `1 - sum(p_i^2)` — probability of misclassifying a random sample. Entropy = `-sum(p_i * log(p_i))` — information disorder. Information Gain = parent impurity - weighted sum of child impurities. CART uses Gini by default; ID3/C4.5 use entropy. Trees greedily pick the split with maximum gain. Deeper trees fit training data better but overfit — prune using max_depth, min_samples_leaf, or cost-complexity pruning (`ccp_alpha` in sklearn).

## Q5: What is the kernel trick in SVM?
**A**: SVMs find the maximum-margin hyperplane. For non-linearly separable data, the kernel trick maps features to a higher-dimensional space where a linear separator exists — without explicitly computing the transformation. K(x_i, x_j) = phi(x_i) . phi(x_j). Common kernels: linear, polynomial `(x.y + c)^d`, RBF `exp(-gamma * ||x-y||^2)`. RBF is the default choice; tune C (margin softness) and gamma (kernel width) via grid search. SVMs are sensitive to feature scaling, so always standardize first.

## Q6: How do you handle imbalanced datasets?
**A**: 1) Class weighting (`class_weight='balanced'` in sklearn). 2) Oversampling minority (SMOTE generates synthetic samples via k-NN interpolation). 3) Undersampling majority. 4) Use precision-recall AUC, F1, or Cohen's kappa instead of accuracy. 5) Threshold tuning — shift the classification threshold from 0.5 based on the PR curve. 6) Ensemble methods like BalancedRandomForest or EasyEnsemble. Never evaluate imbalance handling on ROC-AUC alone — the large negative class makes it look better than reality.

```python
from imblearn.over_sampling import SMOTE
X_res, y_res = SMOTE().fit_resample(X_train, y_train)
```

## Q7: What evaluation metrics would you use for classification?
**A**: Accuracy = (TP+TN)/N — misleading for imbalanced data. Precision = TP/(TP+FP) — "of predicted positives, how many are correct." Recall = TP/(TP+FN) — "of actual positives, how many did we catch." F1 = harmonic mean of precision and recall. ROC-AUC measures discrimination ability across thresholds. PR-AUC is better for rare-event detection. Log loss penalizes confident wrong predictions. Always check the confusion matrix for class-level breakdown.

## Q8: Explain ensemble methods — Bagging, Boosting, Stacking
**A**: Bagging trains models in parallel on bootstrap samples and averages predictions — reduces variance (Random Forest). Boosting trains models sequentially — each model focuses on previous errors via reweighting (AdaBoost) or gradient fitting (Gradient Boosting, XGBoost, LightGBM, CatBoost). Stacking trains a meta-learner on base model predictions. XGBoost uses regularized objective + histogram binning. LightGBM adds leaf-wise growth and Gradient-based One-Side Sampling. CatBoost handles categorical features natively with ordered boosting.

```python
import xgboost as xgb
model = xgb.XGBClassifier(
    n_estimators=500, max_depth=6, learning_rate=0.1,
    subsample=0.8, colsample_bytree=0.8, eval_metric='logloss'
)
model.fit(X_train, y_train, eval_set=[(X_val, y_val)], early_stopping_rounds=50)
```

## Q9: What is cross-validation and why use it?
**A**: K-fold CV splits data into k folds, trains on k-1, tests on 1, rotates k times. Gives a more reliable performance estimate than a single split. Stratified K-fold preserves class ratios. Leave-one-out CV (k=N) is expensive but useful for tiny datasets. Time-series requires walk-forward validation — never shuffle temporal data. Nested CV (inner loop for tuning, outer for evaluation) avoids information leakage during hyperparameter search.

## Q10: How do you detect and handle outliers?
**A**: Detection: Z-score > 3 (assumes normality), IQR method (below Q1-1.5*IQR or above Q3+1.5*IQR), DBSCAN clusters points with few neighbors as noise, Isolation Forest isolates anomalies with random splits. Handling: remove (if data entry errors), cap at percentile (winsorization), log-transform skewed features, or use robust models like RobustScaler + Gradient Boosting that are less sensitive. Investigate before removing — outliers in fraud or anomaly detection are the signal, not noise.

## Q11: What is PCA and when would you use it?
**A**: Principal Component Analysis finds orthogonal directions of maximum variance via eigendecomposition of the covariance matrix. Project data onto top-k components to reduce dimensionality while retaining most variance. Use for: visualization (project to 2D/3D), removing multicollinearity, speeding up training. Downside: components lose interpretability. Standardize features before PCA since it is scale-sensitive. Use `PCA(n_components=0.95)` to retain 95% of variance automatically.

```python
from sklearn.decomposition import PCA
pca = PCA(n_components=0.95)
X_reduced = pca.fit_transform(X_scaled)
print(f"Reduced from {X.shape[1]} to {X_reduced.shape[1]} dimensions")
```

## Q12: How do you engineer features for ML models?
**A**: Numerical: scaling (StandardScaler, MinMaxScaler), binning, log transforms for skewed distributions, polynomial features. Categorical: one-hot encoding (low cardinality), target encoding (high cardinality), ordinal encoding. Text: TF-IDF, word counts, embeddings. DateTime: day of week, month, hour, is_holiday. Domain-specific: ratios, aggregations, rolling statistics. Always check for data leakage — no feature should use information from the target or test set.

## Q13: When would you choose kNN over a more complex model?
**A**: kNN is a lazy learner — no training phase, just stores data and computes distances at prediction time. Good for: small datasets (<10k), low-dimensional features, recommendation systems, anomaly detection. It suffers from the curse of dimensionality (distance becomes meaningless in high dimensions) and slow inference (O(n*d) per query). Always scale features first since kNN is distance-based.

## Q14: Explain K-means and DBSCAN clustering
**A**: K-means partitions n points into k clusters by alternating between assigning points to nearest centroid and recomputing centroids. Sensitive to initialization (use k-means++), assumes spherical clusters, requires k upfront. DBSCAN groups dense regions and labels sparse regions as noise — parameterized by eps (neighborhood radius) and min_samples. Finds arbitrary-shaped clusters, handles outliers, but struggles with varying densities. Use silhouette score or elbow method to evaluate. HDBSCAN relaxes the fixed-eps assumption.

## Q15: How do you handle missing data?
**A**: 1) Deletion: drop rows (>5% missing) or columns (>50% missing). 2) Imputation: mean/median (numerical), mode (categorical), KNN imputer, iterative imputer (MICE). 3) Model-based: XGBoost and CatBoost handle missing values natively. 4) Create a "missing" indicator feature — missingness itself may be informative. Always split data before imputing to prevent leakage. Quantify the missingness pattern first — MCAR, MAR, or MNAR determines the best strategy.

## Q16: How do you select and tune hyperparameters?
**A**: Random search is more efficient than grid search for high-dimensional spaces (Bergstra & Bengio, 2012). Bayesian optimization (Optuna, Hyperopt) builds a surrogate model of the objective and selects promising parameters to evaluate. Key parameters: learning_rate + n_estimators (inverse relationship), max_depth, regularization terms. Use early stopping for gradient boosting. Always tune on a validation set or via cross-validation — never on the test set.

```python
import optuna
def objective(trial):
    lr = trial.suggest_float('learning_rate', 0.01, 0.3, log=True)
    depth = trial.suggest_int('max_depth', 3, 10)
    model = xgb.XGBClassifier(learning_rate=lr, max_depth=depth, n_estimators=500)
    return cross_val_score(model, X, y, cv=5, scoring='f1').mean()
study = optuna.create_study(direction='maximize')
study.optimize(objective, n_trials=50)
```

## Q17: What is feature scaling and why does it matter?
**A**: Many algorithms (SVM, kNN, gradient descent, PCA) are sensitive to feature magnitudes — a feature ranging 0-1000 dominates one ranging 0-1. StandardScaler: `(x - mean) / std` gives zero mean and unit variance. MinMaxScaler: `(x - min) / (max - min)` maps to [0,1]. RobustScaler uses median and IQR, resistant to outliers. Tree-based models are invariant to scaling. Always fit the scaler on training data only, then transform test data.

## Q18: How do you approach an ML problem end-to-end?
**A**: 1) Frame the problem (classification/regression/clustering). 2) Collect and explore data (EDA, distributions, correlations). 3) Clean data (missing values, outliers, duplicates). 4) Feature engineer and select. 5) Choose baseline model (simple, fast). 6) Iterate with more complex models. 7) Tune hyperparameters. 8) Evaluate on held-out test set. 9) Monitor for data drift in production. Start simple — a well-tuned logistic regression often beats a poorly-tuned deep model.

## Q19: What are the common feature selection techniques and how do they differ from feature extraction?
**A**: Filter methods score each feature independently (correlation, chi-square, mutual information, ANOVA) and keep the top-k — fast but ignore feature interactions. Wrapper methods (RFE, forward/backward selection) train a model on subsets — accurate but expensive. Embedded methods (L1 penalty, tree importances, SHAP) select during training — the best balance of cost and quality. Feature extraction (PCA, autoencoders) creates new composite features; selection keeps original ones, preserving interpretability.

```python
from sklearn.feature_selection import SelectKBest, mutual_info_classif
selector = SelectKBest(mutual_info_classif, k=20)
X_sel = selector.fit_transform(X_train, y_train)
```

## Q20: How does logistic regression remain a linear model despite the sigmoid?
**A**: Logistic regression models log-odds as a linear function: `log(p/(1-p)) = w.x + b`. The sigmoid only squashes that linear score into a probability, so the decision boundary is still a hyperplane in feature space. It is trained by maximizing likelihood — equivalently minimizing binary cross-entropy. Coefficients are interpretable: `exp(w)` is the odds multiplier for a one-unit change in that feature.

```python
from sklearn.linear_model import LogisticRegression
model = LogisticRegression(C=1.0, solver='lbfgs', class_weight='balanced')
```

## Q21: Which metrics do you use to evaluate regression models?
**A**: MAE (mean absolute error — robust to outliers, interpretable units), MSE (squares errors, penalizes large deviations), RMSE (same units as target, most common), R-squared or Adjusted R-squared (proportion of variance explained, adjusted penalizes added features), MAPE for scale-free business reporting. Compare RMSE vs MAE: a large gap means outliers dominate the error. Report R-squared with the error metric, and always check residuals for patterns.

## Q22: When do you prefer PR-AUC over ROC-AUC?
**A**: ROC-AUC plots TPR vs FPR and is insensitive to class balance, but on heavily skewed data it looks optimistic because the huge negative pool keeps FPR tiny. PR-AUC plots precision vs recall and focuses only on the positive class — use it for rare-event problems like fraud, disease, churn, or anomaly detection. Key baselines: ROC-AUC baseline is 0.5; PR-AUC baseline equals the positive-class prevalence, so 0.5 PR-AUC is poor on a 1% prevalence problem.

## Q23: What is the curse of dimensionality?
**A**: As the number of features grows, the volume of space explodes and data becomes sparse — distance ratios collapse so all points look equidistant, and distance-based methods (kNN, DBSCAN, kernel SVM) stop differentiating. You need exponentially more samples to maintain coverage. Mitigations: dimensionality reduction (PCA), feature selection, and choosing models that exploit feature subspaces (random forests) or are robust to sparsity.

## Q24: How do you detect and handle multicollinearity?
**A**: Detect with the correlation matrix and Variance Inflation Factor (VIF > 10 signals a problem). Consequences: unstable coefficient estimates with inflated standard errors — small data changes flip signs. Handling: drop one of the correlated pair, combine them (average or ratio), apply PCA, or use L2/Elastic Net regularization which shares weight across correlated features. Tree models are not affected by multicollinearity but can choose among correlated features inconsistently.

## Q25: How do you approach time series forecasting with machine learning?
**A**: Time series breaks the i.i.d. assumption, so order matters. Use walk-forward or `TimeSeriesSplit` — never shuffle temporal data. Engineer lag features (t-1, t-2...), rolling statistics (window mean/std/min/max), and calendar features (day of week, month, holiday). Difference the series or apply transforms to reach stationarity (verify with the ADF test), and decompose trend/seasonal/residual components. Common choices: XGBoost/LightGBM with features, Prophet, or LSTMs — always backtest on expanding windows and mind error propagation from multi-step forecasts.

## Q26: What is the difference between supervised, unsupervised, semi-supervised, and self-supervised learning?
**A**: Supervised learning trains on labeled (X, y) pairs. Unsupervised finds structure without labels — clustering, dimensionality reduction, association rules. Semi-supervised uses a small labeled set plus a large unlabeled corpus (pseudo-labeling, consistency regularization) — common in industry where labels are expensive. Self-supervised generates the label from the data itself (next-token prediction, masked patches) — this is how BERT and GPT scale and why self-supervised pretraining dominates modern ML.

## Q27: What is multinomial logistic regression and when would you use it?
**A**: Multinomial logistic regression extends binary logistic regression to K > 2 classes using the softmax function: `P(y=k) = exp(z_k) / sum(exp(z_j))`. The model learns K weight vectors (one per class) and outputs a probability distribution. It is the natural baseline for multi-class classification when classes are not mutually exclusive. For true multi-label problems, train K independent binary classifiers (one-vs-rest). With K classes, the model learns K-1 independent log-odds ratios against a reference class.

```python
from sklearn.linear_model import LogisticRegression
model = LogisticRegression(multi_class='multinomial', solver='lbfgs', max_iter=1000)
model.fit(X_train, y_train)
print(model.predict_proba(X_test[:1]))  # K probabilities summing to 1
```

## Q28: What is permutation importance and how is it different from built-in feature importance?
**A**: Permutation importance is model-agnostic: it measures the decrease in model performance when a single feature's values are randomly shuffled, breaking the relationship between that feature and the target. Larger drops indicate more important features. Tree-based models provide built-in feature importance (Gini importance or gain), but these can be biased toward high-cardinality features. SHAP values provide local explanations per prediction. Permutation importance is the most reliable general-purpose measure for any black-box model.

```python
from sklearn.inspection import permutation_importance
result = permutation_importance(model, X_val, y_val, n_repeats=10, random_state=42)
for i in result.importances_mean.argsort()[::-1][:5]:
    print(f"{feature_names[i]}: {result.importances_mean[i]:.3f} +/- {result.importances_std[i]:.3f}")
```

## Q29: How do you prevent overfitting in gradient boosting?
**A**: Gradient boosting is prone to overfitting if unregulated. Key controls: lower learning_rate (0.01-0.1) with more n_estimators, early stopping when validation loss plateaus, limit max_depth (3-6 for most problems), increase min_samples_leaf (10-50), use subsample < 1.0 (stochastic gradient boosting — trains each tree on a random 60-80% of data), and apply L1/L2 regularization via reg_alpha and reg_lambda. XGBoost adds max_delta_step for further control. Always monitor the train-validation gap.

```python
model = xgb.XGBClassifier(
    n_estimators=1000, learning_rate=0.05, max_depth=4,
    subsample=0.8, colsample_bytree=0.8,
    reg_alpha=0.1, reg_lambda=1.0
)
model.fit(X_train, y_train, eval_set=[(X_val, y_val)], early_stopping_rounds=50)
```

## Q30: How do you add confidence intervals to model predictions?
**A**: Bootstrap the training data: resample B times, train a model on each, predict on the same test point, and take the 2.5th and 97.5th percentiles of the B predictions. This gives a prediction interval without distributional assumptions. For faster alternatives, use conformal prediction (provides coverage guarantees with finite-sample validity) or MC Dropout (run the same input through the model N times with dropout active, collect variance). In production, prediction intervals help decide when to defer to a human.

```python
import numpy as np
from sklearn.utils import resample
predictions = []
for _ in range(100):
    X_boot, y_boot = resample(X_train, y_train)
    model.fit(X_boot, y_boot)
    predictions.append(model.predict_proba(X_test)[:, 1])
lower = np.percentile(predictions, 2.5, axis=0)
upper = np.percentile(predictions, 97.5, axis=0)
```

## Q31: What loss functions are used in classification and regression, and how do they differ?
**A**: Classification: binary cross-entropy (log loss) penalizes confident wrong predictions, categorical cross-entropy extends it to K classes, and hinge loss (SVM) focuses on margin. Regression: MSE penalizes large errors quadratically (sensitive to outliers), MAE penalizes linearly (robust), Huber loss combines both (quadratic near zero, linear away), and Log-Cosh is a smooth approximation of MAE. For imbalanced classification, focal loss down-weights easy examples. The loss function choice directly shapes what the model optimizes.

```python
import torch.nn as nn
bce = nn.BCELoss()
ce = nn.CrossEntropyLoss()
huber = nn.HuberLoss(delta=1.0)
```

## Q32: What is a partial dependence plot and how do you interpret it?
**A**: A partial dependence plot (PDP) shows the marginal effect of one or two features on the predicted outcome, averaging out the effects of all other features. It reveals whether the relationship is linear, monotonic, or complex. ICE (Individual Conditional Expectation) curves show the same for individual instances, revealing heterogeneity hidden by the PDP average. Use PDPs for model interpretability and to validate that the model learned sensible relationships. Available in scikit-learn's `partial_dependence` and the `PDPbox` library.

```python
from sklearn.inspection import partial_dependence
pdp = partial_dependence(model, X_train, features=['age'], kind='average')
plt.plot(pdp['features'][0], pdp['average'][0])
plt.xlabel('Age'); plt.ylabel('Partial Dependence')
```

## Q33: How do you use learning curves to diagnose model problems?
**A**: Plot training score and validation score as a function of training set size. If both curves converge to a low score (high bias): the model is underfitting — use a more complex model, add features, or reduce regularization. If training score is high but validation score is significantly lower (high variance): the model is overfitting — add more training data, use regularization, or reduce model complexity. If there is a large gap: more data will likely help. If both curves have plateaued: additional data will not help — change the model.

```python
from sklearn.model_selection import learning_curve
train_sizes, train_scores, val_scores = learning_curve(
    model, X, y, cv=5, train_sizes=np.linspace(0.1, 1.0, 10), scoring='f1'
)
plt.plot(train_sizes, train_scores.mean(axis=1), label='Train')
plt.plot(train_sizes, val_scores.mean(axis=1), label='Validation')
plt.xlabel('Training Set Size'); plt.ylabel('F1 Score'); plt.legend()
```

## Q34: What is nested cross-validation and when should you use it?
**A**: Nested CV uses an inner loop for hyperparameter tuning and an outer loop for unbiased performance estimation. The inner loop (e.g., 5-fold) selects the best hyperparameters. The outer loop (e.g., 5-fold) evaluates generalization using those selected parameters, on data the inner loop never saw. This prevents information leakage that occurs when the same data is used for both tuning and final evaluation. Use nested CV when you need an honest estimate of model performance during hyperparameter search — especially for publications or high-stakes applications.

```python
from sklearn.model_selection import cross_val_score, GridSearchCV, StratifiedKFold
inner_cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
outer_cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
grid_search = GridSearchCV(model, param_grid, cv=inner_cv, scoring='f1')
nested_scores = cross_val_score(grid_search, X, y, cv=outer_cv, scoring='f1')
print(f"Nested CV F1: {nested_scores.mean():.3f} +/- {nested_scores.std():.3f}")
```

## Q35: What is the difference between generative and discriminative models?
**A**: Discriminative models learn the decision boundary directly — P(y|x). They model the conditional probability of the label given the features. Examples: logistic regression, SVM, random forest, neural networks. Generative models learn the joint distribution P(x, y) or P(x|y) and use Bayes' rule to classify. Examples: Naive Bayes, Gaussian Mixture Models, HMMs, GANs. Discriminative models generally perform better for classification when data is sufficient. Generative models excel when: training data is scarce (they learn data structure), you need to generate new samples, or you need density estimation. Naive Bayes is a surprising exception — despite its strong independence assumption, it often performs competitively on text classification.

```python
# Discriminative: learns boundary directly
from sklearn.linear_model import LogisticRegression
model = LogisticRegression()  # P(y|x)

# Generative: learns data distribution
from sklearn.naive_bayes import GaussianNB
model = GaussianNB()  # P(x|y), uses Bayes' rule
```

## Q36: What is the bias-variance decomposition of generalization error?
**A**: For a given test point x, the expected prediction error decomposes into: Bias^2 (how far is the average prediction from the true value) + Variance (how much do predictions vary across different training sets) + Irreducible Noise (inherent data noise). High bias means the model is too simple to capture the pattern (underfitting). High variance means the model is too sensitive to training data fluctuations (overfitting). Model complexity trades off bias and variance: as complexity increases, bias decreases but variance increases. The optimal model sits at the minimum of the total error curve. This decomposition explains why ensemble methods work: bagging reduces variance, boosting reduces bias, and the combination captures both.

## Q37: How do you handle categorical variables with very high cardinality?
**A**: High-cardinality categoricals (ZIP codes, product IDs, user IDs with millions of values) cause problems: one-hot encoding creates thousands of sparse features (curse of dimensionality), while label encoding introduces false ordinal relationships. Solutions: 1) Target encoding — replace each category with the mean of the target variable, with smoothing to prevent overfitting. 2) Frequency encoding — replace with the count or frequency of each category. 3) Embedding learned via a neural network. 4) Hashing trick — map categories to a fixed number of buckets. 5) Feature hashing (FeatureHasher in sklearn). CatBoost handles categoricals natively with ordered target statistics. Always use out-of-fold target encoding to prevent leakage.

```python
import category_encoders as ce
encoder = ce.TargetEncoder(cols=['zip_code', 'product_id'], smoothing=10)
X_train_encoded = encoder.fit_transform(X_train, y_train)
X_test_encoded = encoder.transform(X_test)
```

## Q38: What is the difference between model-based and distance-based feature selection?
**A**: Model-based methods train a model and extract feature importance: tree-based (feature_importances_ from Random Forest or XGBoost), linear (absolute coefficient magnitude), or permutation importance. They capture feature interactions and non-linear relationships but are model-dependent. Distance-based methods use statistical tests independent of any model: correlation (Pearson, Spearman), mutual information, chi-square (categorical), ANOVA F-test (numerical vs categorical). They are faster and model-agnostic but ignore feature interactions. Use model-based when you already have a model in the pipeline; use distance-based for fast initial screening. SHAP values provide model-based importance with both local and global explanations.

```python
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators=100).fit(X_train, y_train)
importances = rf.feature_importances_

from sklearn.feature_selection import mutual_info_classif
mi_scores = mutual_info_classif(X_train, y_train)
```

## Q39: How do you handle concept drift in production ML models?
**A**: Concept drift occurs when the relationship between features and target changes over time (e.g., customer behavior shifts, seasonality, economic changes). Detection: monitor model performance metrics (accuracy, F1) on a rolling window, use statistical tests (Page-Hinkley, ADWIN, KS test) on prediction distributions. Handling: 1) Periodic retraining on recent data. 2) Online learning that updates incrementally. 3) Ensemble of models trained on different time windows. 4) Drift detection triggers automatic retraining pipelines. 5) Feature distribution monitoring — if input distributions shift (data drift), the model may also suffer concept drift. Evidently AI and NannyML are tools for production drift monitoring.

## Q40: When would you use a Naive Bayes classifier?
**A**: Naive Bayes assumes features are conditionally independent given the class: P(x1, x2, ...|y) = P(x1|y) * P(x2|y) * ... Despite this strong assumption, it works surprisingly well for: text classification (spam, sentiment), document categorization, and recommendation systems. It is extremely fast to train (O(n*d)), works well with small datasets, handles high-dimensional sparse data (like TF-IDF vectors), and provides probabilistic outputs. Multinomial NB is best for word counts; Bernoulli NB for binary features; Gaussian NB for continuous features. Its main weakness is the independence assumption — correlated features cause overestimated confidence.

```python
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import TfidfVectorizer
vec = TfidfVectorizer(max_features=5000)
X_train_tfidf = vec.fit_transform(train_texts)
nb = MultinomialNB(alpha=1.0)
nb.fit(X_train_tfidf, train_labels)
```

## Q41: What is the difference between model selection and model assessment?
**A**: Model selection chooses the best model/hyperparameters from a set of candidates (which algorithm, which hyperparameters). Model assessment estimates the generalization performance of the selected model on unseen data. The mistake is using the same data for both: if you select the best model based on test set performance, your performance estimate is optimistically biased. Correct approach: use a training set for fitting, a validation set for model selection (hyperparameter tuning), and a held-out test set for final assessment. Nested cross-validation provides an unbiased estimate when data is limited — the inner loop selects, the outer loop assesses.

---

## Common Mistakes

- **Using accuracy for imbalanced data**: A 99%-1% split gives 99% accuracy by always predicting the majority class. Use F1 or PR-AUC instead.
- **Fitting scaler on full data before split**: Causes data leakage — test set statistics influence training preprocessing. Fit on train, transform on test.
- **Ignoring feature scaling for distance-based models**: kNN and SVM produce garbage results when features have different scales.
- **Tuning on test set**: Inflates performance estimates. Use a separate validation set or cross-validation for tuning; keep test set locked until final evaluation.
- **Using too many trees in boosting without early stopping**: Wastes compute and can overfit. Always set early_stopping_rounds with an eval set.
- **Dropping outliers blindly**: Outliers may be the most informative points (fraud, anomalies). Investigate before removing.
- **Assuming linear models can't capture non-linear patterns**: Add polynomial features or use kernel approximations to capture non-linearity while keeping interpretability.
- **Not checking for data leakage**: Features derived from the target variable or future data silently inflate metrics. Audit every feature's derivation.
- **Skipping EDA**: Jumping straight to modeling misses obvious patterns, distributions, and issues visible from simple plots and statistics.
- **Using the same CV strategy for time-series**: Random K-fold shuffles temporal data. Always use walk-forward or TimeSeriesSplit.
- **Confusing correlation with causation**: Correlated features may not have causal relationships — causal inference requires domain knowledge and causal discovery methods, not just statistical association.
- **Not checking class balance before choosing a metric**: Accuracy is misleading for imbalanced data — always inspect the class distribution first.
- **Using L1 when L2 is needed**: L1 drives weights to zero (feature selection); L2 shrinks them proportionally (regularization without sparsity). Misapplication wastes capacity.
- **Skipping cross-validation for hyperparameter search**: A single train-test split gives unreliable estimates — use CV to get robust performance numbers.
- **Overfitting by using too many features without selection**: High-dimensional spaces with irrelevant features hurt distance-based models and increase variance — always filter or select features.

---

## Practice Problems and Worked Examples

**Problem 1: You trained a model with 98% train accuracy but 70% test accuracy.** Diagnose and fix. Worked answer: classic overfitting (high variance) — the model memorized the training set. Fixes: 1) collect more data or use data augmentation; 2) add regularization (L2/L1, or dropout for nets); 3) reduce model complexity (fewer features/nodes); 4) use cross-validation to detect it and early-stop; 5) if very few samples, consider a simpler model (linear/ridge) that generalizes. The gap between train and test is your alarm — narrow it and test accuracy rises.

**Problem 2: Compute precision, recall, F1 given a confusion matrix.** You have TP=40, FP=10, FN=20, TN=130. Worked answer: precision = 40/(40+10) = 0.80; recall = 40/(40+20) = 0.67; F1 = 2*(0.80*0.67)/(0.80+0.67) = 0.73. Meaning: when the model says positive, it's right 80% of the time; it catches 67% of true positives; F1 balances both at 0.73. Always draw the 2x2 table first — it makes these computations trivial and correct.

**Problem 3: Choose between models for a 100k-row tabular dataset with missing values.** Worked answer: start with a baseline (logistic regression or mean predictor), then try gradient-boosted trees (XGBoost/LightGBM) which handle missing values, non-linearity, and feature interactions natively and win on most tabular data. Use cross-validation and compare on log-loss/AUC. Only reach for neural networks if the data is unstructured, huge, or trees plateau. Mention handling missing values (imputation vs tree-native handling), feature encoding, and leakage checks (use the validation set properly, no target leakage).

**Problem 4: An email classifier has 99% accuracy but missing most spam. Fix it.** Worked answer: the data is imbalanced — the spam class is tiny, so predicting "not spam" always yields 99% accuracy. Use precision/recall/F1 (and AUC), resampling (SMOTE, class weights), or threshold tuning to improve recall on spam; evaluate per-class. In practice, tune the decision threshold to balance missing spam (fake negative) vs false alarms (false positive) by business cost. Lead with "accuracy is misleading here" — that's the insight interviewers test.

**Problem 5: Explain how you validate a model before shipping it to production.** Worked answer: 1) split train/validation/test with no leakage and stratified sampling if imbalanced; 2) k-fold CV to estimate performance variance; 3) assess calibration and per-segment performance (not just aggregate); 4) test robustness (adversarial/noisy input) and edge cases; 5) run a shadow/A-B test against the current system in production on live traffic; 6) monitor feature distributions and prediction drift after deploy; 7) define a rollback plan. Validation is a pipeline, not a single split.

**Checklist for any ML answer:**
- [ ] Did you define the evaluation metric that matches the business goal?
- [ ] Did you check for leaky splits and imbalanced classes?
- [ ] Did you mention bias-variance and how you detect each?
- [ ] Did you start with a simple baseline before complex models?
- [ ] Did you plan for regularization, cross-validation, and monitoring after deploy?

---

## Chapter Quiz (5 MCQ)

**Q1**: You have a dataset with 10,000 samples and 500 features. After training a 100-deep decision tree, training accuracy is 100% but test accuracy is 60%. What is the most likely issue?

- A) The model has high bias
- B) The model has high variance (overfitting)
- C) The learning rate is too high
- D) The data is too clean

**Answer: B**

**Q2**: Which regularization technique is most suitable when you believe many of the 500 features are irrelevant?

- A) L2 (Ridge)
- B) Dropout
- C) L1 (Lasso)
- D) Batch normalization

**Answer: C**

**Q3**: In XGBoost, what is the relationship between learning_rate and n_estimators?

- A) They should both be maximized
- B) Lower learning_rate requires more n_estimators for the same performance
- C) They are independent hyperparameters
- D) Higher learning_rate always gives better results

**Answer: B**

**Q4**: You have a binary classification problem with 95% negative and 5% positive samples. Your model predicts all negatives. What is its accuracy and why is this misleading?

- A) 5% — the model is terrible
- B) 95% — the model looks good but catches zero positives
- C) 50% — the model is random
- D) 95% — the model is excellent

**Answer: B**

**Q5**: Which clustering algorithm requires you to specify the number of clusters beforehand and assumes spherical cluster shapes?

- A) DBSCAN
- B) Hierarchical clustering
- C) K-means
- D) Mean Shift

**Answer: C**

**Q6**: Which technique is most suitable when you believe many of the 500 features are irrelevant and want automatic feature selection?

- A) L2 regularization
- B) L1 regularization (Lasso)
- C) Increasing max_depth
- D) Using more training data

**Answer: B**

**Q7**: What is the primary purpose of nested cross-validation?

- A) To speed up hyperparameter tuning
- B) To get an unbiased performance estimate while tuning hyperparameters
- C) To reduce the amount of training data needed
- D) To eliminate the need for a test set

**Answer: B**

**Q8**: When should you prefer PR-AUC over ROC-AUC?

- A) When classes are balanced
- B) When you need to evaluate a clustering algorithm
- C) When the positive class is rare and you care about precision-recall tradeoffs
- D) When you are evaluating a regression model

**Answer: C**

**Q9**: What happens to the decision boundary of an SVM as you increase the C parameter?

- A) The margin widens and more violations are allowed
- B) The margin narrows and fewer misclassifications are tolerated
- C) The model switches to a linear kernel
- D) The model starts overfitting less

**Answer: B**

**Q10**: You train a model with 98% training accuracy and 65% test accuracy. Which combination of techniques would most likely help?

- A) Increase model complexity and add more features
- B) Add regularization and collect more training data
- C) Reduce training data and increase test data
- D) Switch to a simpler model and remove features

**Answer: B**

---

## Summary and Key Takeaways

**The supervised learning formula**: model = parameters; training = minimize a loss over labeled data; generalization = perform well on unseen data. Nail the train/validation/test split and the bias-variance trade-off before touching any algorithm.

**Algorithms cheat-sheet**:
- Linear/Logistic regression — baseline, interpretable, linear decision boundary.
- Decision trees / Random Forest — handle non-linearity, feature interactions, tabular data.
- SVM — strong margin classifier, kernels for non-linearity, works well in high-dimensions.
- k-NN — instance-based, no training, sensitive to scale and curse of dimensionality.
- Naive Bayes — fast, probabilistic, strong baseline for text.

**Evaluation to memorize**: accuracy (class-balanced only), precision = TP/(TP+FP), recall = TP/(TP+FN), F1 = harmonic mean, AUC-ROC = ranking quality. Use confusion matrix, cross-validation, and learning curves to diagnose underfit (high bias) vs overfit (high variance).

**Prevention of overfitting**: regularization (L1/L2), more data, early stopping, cross-validation, feature selection, ensembling. L1 gives sparse models; L2 shrinks weights smoothly.

**Interview one-liners to reuse**:
- "I'd split 70/15/15, use stratified k-fold for class imbalance, and start with a baseline before complex models."
- "Underfitting is high bias (train and test both poor); overfitting is high variance (train great, test poor)."
- "Precision answers 'when you predict positive, how often right?'; recall answers 'of all true positives, how many found?'"
- "Gradient descent walks down the loss surface; learning rate too high diverges, too low crawls."
- "For imbalanced data, use precision/recall/AUC and resampling, never raw accuracy."

**Serving tip**: most interview questions want the reasoning — explain the trade-offs, the assumptions, and how you would validate — not just the answer.

Build mental muscle by implementing k-NN, linear regression, and logistic regression from scratch once; it makes every downstream algorithm click.

---

## Next

- `09-dl/interview/qa.md` — Deep Learning interview questions (backprop, CNNs, RNNs, optimization)
- `24-statistics/interview/ab-testing-qa.md` — Probability, statistics, and hypothesis testing foundations
- `11-llms/interview/qa.md` — LLM-specific interview questions for AI engineering roles
- `gap-closure/ml-system-design-cases.md` — ML system design case walkthroughs for on-site rounds
- `gap-closure/derivations-workbook.md` — Hand-written derivations of core ML math
- `placement/08-ml/practice/` — Hands-on ML practice files
