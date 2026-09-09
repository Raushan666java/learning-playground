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

---

## Next

- `09-dl/interview/qa.md` — Deep Learning interview questions (backprop, CNNs, RNNs, optimization)
- `24-statistics/interview/ab-testing-qa.md` — Probability, statistics, and hypothesis testing foundations
- `11-llms/interview/qa.md` — LLM-specific interview questions for AI engineering roles
- `gap-closure/ml-system-design-cases.md` — ML system design case walkthroughs for on-site rounds
- `gap-closure/derivations-workbook.md` — Hand-written derivations of core ML math
- `placement/08-ml/practice/` — Hands-on ML practice files