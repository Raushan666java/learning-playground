# Machine Learning Interview Q&A (50 Questions)

---

## Regression (10 Questions)

### Q1: What is the difference between MSE and MAE as loss functions?
**Answer:**
- MSE (Mean Squared Error): Average of squared differences between predicted and actual values
- MAE (Mean Absolute Error): Average of absolute differences between predicted and actual values
- MSE penalizes large errors more heavily due to squaring. MAE treats all errors equally
- MSE is differentiable everywhere, making it easier for gradient-based optimization
- MAE is more robust to outliers because it does not amplify them
- RMSE (Root MSE) is in the same unit as the target variable, making it more interpretable than MSE

### Q2: Explain gradient descent and its variants.
**Answer:**
- Gradient descent updates model parameters in the direction of steepest descent of the loss function
- Learning rate controls step size. Too large causes overshooting, too small causes slow convergence
- Batch gradient descent: Uses entire dataset per update. Stable but slow on large datasets
- Stochastic gradient descent (SGD): Uses one sample per update. Noisy but can escape local minima
- Mini-batch SGD: Uses a batch (e.g., 32-256 samples). Best of both worlds, standard in practice
- Momentum: Accumulates past gradients to accelerate convergence and dampen oscillations
- Adam: Combines momentum with adaptive learning rates per parameter. Most popular optimizer

### Q3: What is the difference between L1 and L2 regularization?
**Answer:**
- L1 (Lasso): Adds absolute value of weights to loss. Encourages sparsity (many weights become exactly zero)
- L2 (Ridge): Adds squared value of weights to loss. Encourages small but non-zero weights
- L1 performs feature selection automatically. L2 keeps all features but reduces their impact
- L1 is not differentiable at zero (subgradient needed). L2 is differentiable everywhere
- Elastic Net combines both L1 and L2 for benefits of each
- Use L1 when you suspect many irrelevant features. Use L2 when all features are somewhat relevant

### Q4: What is multicollinearity and how does it affect regression?
**Answer:**
- Multicollinearity occurs when two or more independent variables are highly correlated
- Effects: Unstable coefficient estimates, large standard errors, coefficients become unreliable for interpretation
- Detection: Variance Inflation Factor (VIF > 5-10 indicates high multicollinearity), correlation matrix
- Solutions: Remove one of the correlated features, combine features (PCA), use regularization (Ridge regression)
- Multicollinearity does not affect prediction accuracy, only coefficient interpretability
- In practice, Ridge regression handles moderate multicollinearity well

### Q5: How do you evaluate a regression model?
**Answer:**
- R-squared: Proportion of variance explained by the model (0 to 1). Higher is better but always increases with more features
- Adjusted R-squared: Penalizes for adding features that do not improve the model
- MAE: Average absolute error. Easy to interpret in original units
- RMSE: Root mean squared error. Penalizes large errors more, same unit as target
- Cross-validation: Split data into k folds, train on k-1, test on 1. Repeat and average. Most reliable estimate
- Residual analysis: Plot residuals vs predicted. Should show no pattern (random scatter). Patterns indicate model misspecification

### Q6: When does linear regression fail?
**Answer:**
- Non-linear relationships: Linear regression assumes a linear relationship between features and target
- Multicollinearity: Highly correlated features make coefficient estimates unstable
- Heteroscedasticity: Non-constant variance of errors violates assumptions
- Outliers: Linear regression is sensitive to outliers (minimizes squared errors)
- Non-normal residuals: Affects confidence intervals and hypothesis tests (not predictions)
- High dimensionality: More features than samples leads to overfitting
- Alternatives: Polynomial regression, tree-based models, neural networks

### Q7: What is polynomial regression and when do you use it?
**Answer:**
- Polynomial regression extends linear regression by adding polynomial terms (x^2, x^3) as features
- Still linear in parameters, so it is a form of linear regression
- Use when the relationship between features and target is non-linear but can be approximated by a polynomial
- Risk of overfitting with high-degree polynomials (Runge's phenomenon)
- Always use cross-validation to choose the polynomial degree
- Regularization (Ridge/Lasso) helps control overfitting in polynomial regression

### Q8: What is the bias-variance tradeoff?
**Answer:**
- Bias: Error from wrong assumptions in the model. High bias causes underfitting (misses true patterns)
- Variance: Error from sensitivity to fluctuations in training data. High variance causes overfitting
- Total error = Bias^2 + Variance + Irreducible error (noise)
- Simple models (linear regression): High bias, low variance
- Complex models (deep trees, neural nets): Low bias, high variance
- Goal: Find the sweet spot that minimizes total error. Use cross-validation to find optimal complexity
- Regularization, ensembles, and proper feature selection help balance bias and variance

### Q9: What are the assumptions of linear regression?
**Answer:**
- Linearity: Relationship between features and target is linear
- Independence: Observations are independent of each other (no autocorrelation)
- Homoscedasticity: Constant variance of residuals across all levels of features
- Normality: Residuals are normally distributed (affects inference, not prediction)
- No multicollinearity: Features are not highly correlated with each other
- No endogeneity: Independent variables are not correlated with the error term
- Violation of these assumptions affects coefficient interpretation and statistical tests, but not necessarily prediction accuracy

### Q10: How do you handle outliers in regression?
**Answer:**
- Detect outliers using: Z-score (|z| > 3), IQR method (below Q1-1.5*IQR or above Q3+1.5*IQR), or residual plots
- Investigate first: Is it a data entry error, measurement error, or a genuine extreme value?
- Remove if it is a data error or does not represent the population you want to model
- Use robust regression: Huber regression, RANSAC, or Theil-Sen estimator (less sensitive to outliers)
- Transform the target variable: Log transform can reduce the impact of outliers
- Use MAE instead of MSE as the loss function (less sensitive to outliers)
- Keep outliers if they represent rare but real events that the model should handle

---

## Classification (10 Questions)

### Q11: How does logistic regression work?
**Answer:**
- Logistic regression predicts probability that an instance belongs to a particular class using the sigmoid function
- Sigmoid: sigma(z) = 1 / (1 + e^-z), where z = w*x + b. Output is between 0 and 1
- Decision boundary is linear in feature space (despite the name, it is a classification algorithm)
- Loss function: Binary cross-entropy (log loss). Penalizes confident wrong predictions heavily
- Multi-class extension: Softmax function for K classes. Multiple logistic regression
- Interpretation: Coefficients represent log-odds change per unit increase in feature
- Advantages: Probabilistic output, interpretable, fast to train, good baseline

### Q12: What is the confusion matrix and derived metrics?
**Answer:**
- True Positive (TP): Correctly predicted positive. True Negative (TN): Correctly predicted negative
- False Positive (FP): Incorrectly predicted positive (Type I error). False Negative (FN): Incorrectly predicted negative (Type II error)
- Accuracy: (TP + TN) / Total. Misleading with imbalanced classes
- Precision: TP / (TP + FP). Of all predicted positives, how many are actually positive
- Recall (Sensitivity): TP / (TP + FN). Of all actual positives, how many are correctly identified
- F1 Score: Harmonic mean of precision and recall: 2 * (P * R) / (P + R)
- Choose precision when FP is costly (spam filtering). Choose recall when FN is costly (disease detection)

### Q13: What is the ROC curve and AUC?
**Answer:**
- ROC curve plots True Positive Rate (recall) vs False Positive Rate at various classification thresholds
- AUC (Area Under Curve) measures overall model ability to distinguish between classes (0.5 = random, 1.0 = perfect)
- AUC is threshold-independent. It evaluates the model across all possible thresholds
- AUC = 0.5: Model has no discriminative ability (random guessing)
- AUC > 0.9: Excellent model. AUC 0.7-0.9: Good. AUC < 0.7: Poor
- For imbalanced classes, use Precision-Recall AUC instead of ROC AUC
- ROC AUC can be misleading when the positive class is rare (FP rate denominator includes many TNs)

### Q14: How do you handle class imbalance?
**Answer:**
- Resampling: Oversample minority class (SMOTE, random oversampling) or undersample majority class
- Class weights: Assign higher weight to minority class in the loss function (most algorithms support this)
- Ensemble methods: BalancedRandomForest, EasyEnsemble, BalancedBaggingClassifier
- Anomaly detection: If extreme imbalance (1:1000+), treat minority class as anomaly detection problem
- Evaluation: Do not use accuracy. Use F1, Precision-Recall AUC, or Matthews Correlation Coefficient
- Data augmentation: Generate synthetic samples for the minority class (especially in images, text)
- Collect more data for the minority class if possible

### Q15: What is the difference between precision and recall?
**Answer:**
- Precision: TP / (TP + FP). Answers: Of all the items the model flagged as positive, how many are actually positive?
- Recall: TP / (TP + FN). Answers: Of all the actual positive items, how many did the model correctly find?
- High precision means few false positives. High recall means few false negatives
- Tradeoff: Increasing the classification threshold increases precision but decreases recall
- Real-world example (medical diagnosis): High recall is critical (do not miss disease). High precision reduces unnecessary treatments
- F1 score balances both. Choose based on business cost of FP vs FN

### Q16: What is log loss (cross-entropy loss)?
**Answer:**
- Log loss measures the performance of a classification model where output is a probability between 0 and 1
- Formula: -[y * log(p) + (1-y) * log(1-p)] for binary classification
- Penalizes confident wrong predictions exponentially more than correct predictions
- A model predicting 0.99 for a true positive has low log loss. Predicting 0.01 for a true positive has very high log loss
- Lower log loss is better. Range is 0 to infinity
- Used as the training objective for logistic regression, neural network classifiers, and gradient boosting
- More informative than accuracy because it captures the confidence of predictions

### Q17: What is the difference between one-vs-rest and one-vs-one for multi-class classification?
**Answer:**
- One-vs-Rest (OvR): Train K binary classifiers (one per class). Each classifier distinguishes its class from all others
- One-vs-One (OvO): Train K*(K-1)/2 binary classifiers (one for each pair of classes). Majority vote determines the class
- OvR: Simpler, trains K models, faster for large datasets, works with algorithms that do not handle multi-class natively
- OvO: Trains more models but each uses less data (only two classes). Better for small datasets
- Most libraries (scikit-learn) use OvR by default for linear models. SVM uses OvO by default
- Both can be combined with any binary classifier to handle multi-class problems

### Q18: How does a Support Vector Machine (SVM) work?
**Answer:**
- SVM finds the hyperplane that maximizes the margin (distance) between the two classes
- Support vectors are the data points closest to the decision boundary that define the margin
- Hard margin SVM: No misclassification allowed. Sensitive to outliers
- Soft margin SVM (C parameter): Allows some misclassification. C controls the tradeoff between margin size and misclassification
- Kernel trick: Maps data to higher dimensions where it becomes linearly separable without computing the transformation explicitly
- Common kernels: Linear, RBF (Gaussian), Polynomial
- SVM works well in high-dimensional spaces and when the number of features exceeds the number of samples

### Q19: What is Naive Bayes and when is it used?
**Answer:**
- Naive Bayes applies Bayes' theorem with the assumption that features are conditionally independent given the class
- P(class|features) = P(features|class) * P(class) / P(features)
- Despite the "naive" independence assumption, it works surprisingly well in practice (especially text classification)
- Variants: GaussianNB (continuous features), MultinomialNB (count data, text), BernoulliNB (binary features)
- Advantages: Fast training, works with small datasets, good baseline for text classification, handles high dimensions
- Disadvantages: Independence assumption is often violated, cannot learn feature interactions
- Common use: Spam filtering, sentiment analysis, document categorization

### Q20: What is the difference between hard and soft margin in classification?
**Answer:**
- Hard margin: Strictly separates classes with no misclassification. Maximum margin is found under this constraint
- Soft margin: Allows some misclassification points (slack variables). Controlled by the C parameter
- Small C: Larger margin, more misclassifications allowed (more regularization)
- Large C: Smaller margin, fewer misclassifications (less regularization, risk of overfitting)
- Hard margin only works if data is perfectly linearly separable. Real-world data rarely is
- Soft margin is the practical default. C is tuned via cross-validation
- Hard margin is also applicable in kernel SVM but with soft margin being the practical choice

---

## Trees & Ensembles (10 Questions)

### Q21: How does a decision tree work?
**Answer:**
- Decision tree recursively splits data based on feature values that best separate the classes (or minimize regression error)
- Splitting criteria: Information Gain (entropy reduction) for classification, Variance reduction for regression
- Each internal node represents a feature test, each leaf represents a prediction
- Training: Greedy algorithm. At each node, find the split that maximizes purity gain
- Pruning: Pre-pruning (max depth, min samples per leaf) or post-pruning (grow fully, then remove low-value branches)
- Advantages: Interpretable, no feature scaling needed, handles mixed data types, captures non-linear relationships
- Disadvantages: Prone to overfitting, unstable (small data changes produce different trees), biased toward high-cardinality features

### Q22: What is the difference between ID3, C4.5, and CART?
**Answer:**
- ID3: Uses information gain, works with categorical features only, no pruning, no missing value handling
- C4.5 (successor to ID3): Uses gain ratio (normalizes information gain), handles continuous features, handles missing values, supports pruning
- CART (Classification and Regression Trees): Uses Gini impurity (classification) or MSE (regression), produces binary trees only, supports both classification and regression
- Gini impurity: Measures probability of misclassifying a randomly chosen element. Range 0 to 0.5
- Entropy: Measures disorder/impurity. Range 0 to 1. Information gain = parent entropy - weighted child entropy
- Gini is slightly faster to compute than entropy. In practice, they produce very similar trees

### Q23: What is the difference between Gini impurity and entropy?
**Answer:**
- Gini: 1 - sum(p_i^2). Range [0, 0.5] for binary classification. 0 means pure (all same class)
- Entropy: -sum(p_i * log2(p_i)). Range [0, 1]. 0 means pure, 1 means maximum impurity (50/50 split)
- Gini tends to isolate the most frequent class into its own branch. Entropy tends to produce more balanced splits
- In practice, the difference is minimal. CART uses Gini by default, ID3/C4.5 use entropy
- Gini is computationally slightly cheaper (no logarithm). For very large datasets, this can matter
- Both are valid splitting criteria. The choice rarely affects final model performance significantly

### Q24: How does Random Forest work?
**Answer:**
- Ensemble of decision trees, each trained on a random bootstrap sample of the data
- At each split, only a random subset of features is considered ( decorrelates the trees)
- Classification: Majority vote across all trees. Regression: Average of all tree predictions
- Reduces overfitting compared to a single decision tree by averaging out individual tree variance
- Key hyperparameters: Number of trees (more is better, diminishing returns), max features (typically sqrt for classification)
- Out-of-bag (OOB) error: Each tree is trained on ~63% of data. The remaining ~37% can be used as a validation set for free
- Feature importance: Average decrease in impurity across all trees for each feature

### Q25: What is the difference between bagging and boosting?
**Answer:**
- Bagging (Bootstrap Aggregating): Train multiple models independently on random subsets of data, then average/vote. Reduces variance
- Boosting: Train models sequentially. Each new model focuses on the errors of the previous one. Reduces bias
- Bagging example: Random Forest. Parallel training, each tree is independent
- Boosting example: AdaBoost, Gradient Boosting, XGBoost. Sequential training, each model corrects the previous
- Bagging is better for high-variance, low-bias models (deep decision trees). Boosting is better for high-bias, low-variance models (weak learners)
- Bagging is easier to parallelize. Boosting requires sequential training
- Boosting is more prone to overfitting if not carefully regularized

### Q26: How does XGBoost work and why is it popular?
**Answer:**
- XGBoost is an optimized gradient boosting library that builds trees sequentially, each correcting residual errors
- Objective: Minimize loss function plus a regularization term (L1/L2 on leaf weights) to prevent overfitting
- Second-order Taylor expansion of the loss function enables faster convergence (uses both gradient and Hessian)
- Exact greedy algorithm for split finding, with histogram-based approximation for large datasets
- Column subsampling (like Random Forest), learning rate (shrinkage), and early stopping for regularization
- Handles missing values natively (learns the best direction for missing values at each split)
- Highly optimized: Parallel tree construction, cache-aware access, out-of-core computation for large datasets

### Q27: What is gradient boosting and how does it differ from AdaBoost?
**Answer:**
- Gradient Boosting: Minimizes any differentiable loss function by adding trees that predict the negative gradient of the loss
- AdaBoost: Specifically uses exponential loss. Misclassified samples get higher weights for the next model
- Gradient Boosting is more general: works with any loss function (log loss, MSE, Huber loss)
- AdaBoost adjusts sample weights. Gradient Boosting fits residuals (negative gradients)
- Both are sequential ensemble methods that build weak learners iteratively
- Gradient Boosting with decision trees is the foundation of XGBoost, LightGBM, and CatBoost
- AdaBoost is more sensitive to outliers (exponential loss amplifies them). Gradient Boosting with Huber loss is more robust

### Q28: How do you interpret feature importance from tree-based models?
**Answer:**
- Mean Decrease in Impurity (MDI): Sum of impurity reduction at each split using a feature, averaged across all trees
- Mean Decrease in Accuracy (permutation importance): Shuffle a feature's values, measure decrease in model accuracy
- Permutation importance is more reliable and model-agnostic. MDI can be biased toward high-cardinality features
- SHAP values: Game-theoretic approach. Provides local (per-prediction) and global feature importance
- SHAP shows both the magnitude and direction of each feature's impact on individual predictions
- Feature importance alone is not enough: Check for feature interactions and correlated features
- In Random Forest and XGBoost, use built-in feature_importances_ attribute with caution (interpret carefully)

### Q29: What is pruning in decision trees and why is it needed?
**Answer:**
- Pruning removes branches that provide little predictive power to reduce overfitting
- Pre-pruning (early stopping): Set max_depth, min_samples_split, min_samples_leaf before training
- Post-pruning: Grow the full tree first, then remove branches that do not improve validation performance
- Cost-complexity pruning (minimal cost-complexity): Find the subtree that minimizes loss + alpha * number of leaves
- Reduced error pruning: Remove nodes that do not decrease validation error
- Pre-pruning is faster but risks stopping too early (horizon effect). Post-pruning is more thorough
- In ensemble methods (Random Forest, XGBoost), pruning is less critical because overfitting is controlled by the ensemble

### Q30: When would you choose a decision tree over a neural network?
**Answer:**
- Decision tree: When interpretability is critical, when data is tabular with mixed types, when you need fast training
- Neural network: When data is unstructured (images, text, audio), when you have very large datasets, when patterns are complex and non-linear
- Decision trees handle missing values, categorical features, and feature scaling is not needed
- Neural networks require feature engineering, extensive hyperparameter tuning, and large amounts of data
- For most tabular data tasks, gradient boosting (XGBoost/LightGBM) outperforms neural networks
- Decision trees provide feature importance and are easier to explain to non-technical stakeholders
- Regulatory requirements (banking, healthcare) often mandate interpretable models like decision trees

---

## Unsupervised Learning (8 Questions)

### Q31: How does K-means clustering work?
**Answer:**
- K-means partitions data into K clusters by minimizing within-cluster sum of squares (inertia)
- Steps: (1) Randomly initialize K centroids, (2) Assign each point to nearest centroid, (3) Update centroids as mean of assigned points, (4) Repeat steps 2-3 until convergence
- Convergence: When centroids stop moving or assignments stop changing
- Limitations: Must specify K in advance, assumes spherical clusters, sensitive to initialization, sensitive to outliers
- K-means++ initialization: Smarter centroid initialization that spreads them out, reduces bad local optima
- Time complexity: O(n * K * d * iterations). Fast and scalable
- Use when: K is known or can be estimated, clusters are roughly equal size and spherical, dataset is large

### Q32: How do you choose the optimal number of clusters (K)?
**Answer:**
- Elbow method: Plot inertia (within-cluster sum of squares) vs K. Look for the "elbow" where the rate of decrease sharply slows
- Silhouette score: Measures how similar a point is to its own cluster vs other clusters. Range [-1, 1]. Higher is better
- Gap statistic: Compares within-cluster dispersion to that expected under a null reference distribution
- Calinski-Harabasz index: Ratio of between-cluster dispersion to within-cluster dispersion. Higher is better
- Domain knowledge: Sometimes the business problem dictates the number of clusters
- In practice, the elbow is often not clear. Use multiple methods and domain knowledge together
- Silhouette analysis per cluster helps identify if K is too small (some clusters are poorly defined)

### Q33: What is PCA and when would you use it?
**Answer:**
- Principal Component Analysis reduces dimensionality by projecting data onto directions of maximum variance
- Steps: (1) Standardize data, (2) Compute covariance matrix, (3) Find eigenvectors and eigenvalues, (4) Project data onto top-k eigenvectors
- First principal component captures maximum variance, second captures maximum remaining variance (orthogonal to first)
- Use cases: Dimensionality reduction for visualization, noise reduction, feature decorrelation, preprocessing before other algorithms
- Limitations: Assumes linear relationships, components may not be interpretable, sensitive to feature scaling
- Explained variance ratio tells you how much information each component retains
- Choose k components such that cumulative explained variance exceeds a threshold (e.g., 95%)

### Q34: What is the difference between PCA and t-SNE?
**Answer:**
- PCA: Linear dimensionality reduction. Preserves global structure. Deterministic. Scalable
- t-SNE: Non-linear dimensionality reduction. Preserves local neighborhood structure. Non-deterministic. Computationally expensive
- PCA finds orthogonal directions of maximum variance. t-SNE models pairwise similarities using probability distributions
- Use PCA for: preprocessing, feature reduction, understanding global variance structure
- Use t-SNE for: 2D/3D visualization of high-dimensional data, exploring local clusters
- t-SNE hyperparameters (perplexity, learning rate) significantly affect the output. Multiple runs give different results
- PCA is reversible (can reconstruct approximate original data). t-SNE is not (it is for visualization only)

### Q35: How does DBSCAN work and what are its advantages over K-means?
**Answer:**
- DBSCAN (Density-Based Spatial Clustering of Applications with Noise) groups points that are closely packed together
- Parameters: eps (neighborhood radius), min_samples (minimum points to form a dense region)
- Three types of points: Core (has min_samples neighbors within eps), Border (within eps of core but not enough neighbors), Noise (neither core nor border)
- Advantages over K-means: Does not need K specified, finds arbitrary-shaped clusters, identifies outliers as noise, works with varying densities
- Disadvantages: Struggles with varying density clusters, sensitive to eps and min_samples parameters, does not scale well to very high-dimensional data
- Use DBSCAN when clusters are non-spherical, when you want to detect outliers, when the number of clusters is unknown

### Q36: What is anomaly detection and what methods are used?
**Answer:**
- Anomaly detection identifies data points that significantly deviate from the expected pattern (outliers, fraud, defects)
- Statistical methods: Z-score, Grubbs test, IQR method. Simple but assume specific distributions
- Isolation Forest: Isolates anomalies by random splits. Anomalies need fewer splits to isolate. Efficient and scalable
- One-Class SVM: Learns a boundary around normal data. Points outside the boundary are anomalies
- Autoencoders: Neural network trained to reconstruct normal data. High reconstruction error indicates anomaly
- Local Outlier Factor (LOF): Compares local density of a point to its neighbors. Low-density points are anomalies
- Use case selection: Isolation Forest for large datasets, One-Class SVM for smaller datasets, Autoencoders for complex patterns

### Q37: What is the difference between hierarchical and partitional clustering?
**Answer:**
- Partitional clustering (K-means): Divides data into K non-overlapping clusters. Each point belongs to exactly one cluster
- Hierarchical clustering: Creates a tree of clusters (dendrogram). Can be agglomerative (bottom-up) or divisive (top-down)
- Agglomerative: Start with each point as its own cluster. Merge closest pairs until one cluster remains
- Divisive: Start with all points in one cluster. Split until each point is its own cluster
- Hierarchical does not require K upfront. The dendrogram allows cutting at different levels
- Partitional is faster (O(n*K) vs O(n^2) or O(n^3) for hierarchical)
- Hierarchical is better for small datasets where the cluster structure needs to be explored

### Q38: What is the elbow method and what are its limitations?
**Answer:**
- Elbow method plots within-cluster sum of squares (inertia) against number of clusters K
- The "elbow" point where the rate of decrease sharply changes suggests the optimal K
- Intuition: Adding clusters beyond the true K does not significantly reduce inertia
- Limitations: The elbow is often not a sharp point but a gradual curve, making it subjective
- For well-separated, equally-sized clusters, the elbow is clear. For overlapping or unequal clusters, it is ambiguous
- Silhouette score provides a more quantitative alternative
- Always combine elbow method with domain knowledge and other validation metrics
- In some cases, there is no clear elbow at all, requiring alternative approaches

---

## ML Workflow (8 Questions)

### Q39: What is the correct way to split data into train, validation, and test sets?
**Answer:**
- Typical split: 70-80% training, 10-15% validation, 10-15% test
- The test set must never be used during training or hyperparameter tuning. It is the final holdout for honest evaluation
- Validation set is used for model selection and hyperparameter tuning during training
- Stratified split: Maintain class proportions across all splits (important for classification)
- Time series split: Never use future data for training. Use rolling window or expanding window splits
- Data leakage: Any information from test/validation that influences training leads to overly optimistic performance estimates
- For small datasets: Use k-fold cross-validation instead of a single validation split

### Q40: What is k-fold cross-validation?
**Answer:**
- Data is divided into k equal folds. For each fold, train on k-1 folds and validate on the remaining fold
- Repeat k times so each fold serves as the validation set once. Average the k validation scores
- Common values: k=5 or k=10. k=n (leave-one-out) for very small datasets
- Benefits: Every data point is used for both training and validation. More reliable performance estimate
- Stratified k-fold: Each fold maintains the original class distribution
- Nested cross-validation: Outer loop for performance estimation, inner loop for hyperparameter tuning. Unbiased estimate
- Downside: k times more computation than a single train-validation split

### Q41: What is data leakage and how do you prevent it?
**Answer:**
- Data leakage occurs when information from outside the training dataset (including validation/test) influences the model
- Target leakage: Features that are derived from the target variable or would not be available at prediction time
- Train-test contamination: Information from test set leaks into training (e.g., fitting scaler on all data before splitting)
- Prevention: Split data before any preprocessing, fit scalers/encoders only on training data, apply transforms to validation/test
- Feature engineering must use only training data statistics (e.g., mean imputation uses training mean only)
- Time-based leakage: Using future data to predict the past. Always split by time for temporal data
- Common mistake: Fitting PCA or feature selection on the entire dataset before splitting

### Q42: What is feature engineering and why is it important?
**Answer:**
- Feature engineering creates new input features from raw data to improve model performance
- Numerical: Log transform, polynomial features, binning, interaction features, ratio features
- Categorical: One-hot encoding, label encoding, target encoding, frequency encoding, embedding
- Text: TF-IDF, bag of words, word embeddings, n-grams, sentiment scores
- Date/Time: Day of week, month, is weekend, time since event, cyclical encoding (sin/cos)
- Domain-specific features: For fraud detection, create features like transaction frequency, average amount, time since last transaction
- Good features can outperform complex models. Simple model with good features often beats complex model with raw features

### Q43: When and why do you scale features?
**Answer:**
- Scale features when the algorithm is distance-based or uses gradient descent (KNN, SVM, neural networks, PCA, K-means)
- Do not scale for tree-based models (decision trees, Random Forest, XGBoost) because they are invariant to monotonic transformations
- Standardization (Z-score): (x - mean) / std. Zero mean, unit variance. Good default choice
- Min-Max scaling: (x - min) / (max - min). Scales to [0, 1]. Sensitive to outliers
- Robust scaling: (x - median) / IQR. Robust to outliers
- Always fit the scaler on training data only, then transform validation and test data
- Scaling affects regularization: Regularization penalizes coefficients. Unscaled features have different scales, so penalties are unfair

### Q44: How do you handle missing data?
**Answer:**
- First understand why data is missing: MCAR (missing completely at random), MAR (missing at random), MNAR (missing not at random)
- Simple imputation: Mean/median/mode for numerical, mode for categorical. Quick but reduces variance
- Advanced imputation: KNN imputation (uses similar samples), MICE (iterative multivariate imputation)
- Indicator variables: Add a binary column indicating whether the value was missing. Captures the pattern of missingness
- Drop rows: Only if missing data is very small (<5%) and MCAR. Dropping loses information
- Drop columns: If a column has too many missing values (>40-50%), it may not be useful
- Tree-based models (XGBoost, LightGBM) handle missing values natively and often perform well without explicit imputation

### Q45: What is feature selection and what methods exist?
**Answer:**
- Feature selection identifies the most relevant features and removes irrelevant or redundant ones
- Filter methods: Select features based on statistical tests (correlation, mutual information, chi-squared). Fast, model-agnostic
- Wrapper methods: Use model performance to evaluate feature subsets (forward selection, backward elimination, recursive feature elimination). More accurate but expensive
- Embedded methods: Feature selection built into the training algorithm (L1 regularization, tree feature importance)
- Remove low-variance features, highly correlated features (keep one of each pair), and irrelevant features
- Benefits: Reduces overfitting, improves training speed, better interpretability
- Be careful: Feature selection should use only training data. Apply the same selected features to test data

### Q46: How do you handle categorical features with high cardinality?
**Answer:**
- One-hot encoding creates too many sparse columns for high-cardinality features (e.g., zip codes, user IDs)
- Target encoding: Replace category with the mean of the target variable for that category. Risk of overfitting
- Frequency encoding: Replace category with its frequency in the training data
- Hashing trick: Hash categories into a fixed number of buckets. Some collisions but memory-efficient
- Embedding: Learn a dense vector representation for each category (common in deep learning)
- Grouping: Combine rare categories into an "Other" category. Reduce cardinality before encoding
- Leave-one-out target encoding: For each sample, compute target mean excluding that sample. Reduces overfitting

### Q47: What is the difference between model selection and model evaluation?
**Answer:**
- Model selection: Choosing the best model/hyperparameters from candidates. Uses validation set or cross-validation
- Model evaluation: Estimating how the selected model performs on unseen data. Uses the test set
- Pipeline: Train multiple model variants with different hyperparameters on training data, evaluate on validation, select best, evaluate once on test
- Test set is used only once at the very end. Repeated use leads to overfitting to the test set
- Nested cross-validation: Unbiased estimate of model performance that accounts for the hyperparameter tuning process
- Common mistake: Reporting validation performance as final performance. True performance is estimated from the test set

---

## Misc Interview (4 Questions)

### Q48: What is the curse of dimensionality and how do you combat it?
**Answer:**
- As the number of features increases, the data becomes increasingly sparse in the feature space
- Distance metrics lose meaning in high dimensions (all points become approximately equidistant)
- More features require exponentially more data to maintain statistical significance
- Overfitting increases because the model has more parameters relative to the number of samples
- Combat strategies: Dimensionality reduction (PCA, t-SNE), feature selection, regularization, collect more data
- Rule of thumb: You need at least 10x more samples than features for reliable learning
- Tree-based models are less affected because they consider features independently at each split

### Q49: What is the difference between underfitting and overfitting? How do you fix each?
**Answer:**
- Underfitting: Model is too simple to capture the underlying pattern. Low training accuracy, low validation accuracy
- Overfitting: Model learns noise in training data. High training accuracy, low validation accuracy (large generalization gap)
- Fix underfitting: Use a more complex model, add more features, reduce regularization, train longer, reduce constraints
- Fix overfitting: More training data, regularization (L1/L2), dropout (neural networks), early stopping, reduce model complexity, data augmentation, ensemble methods
- Diagnosis: Learning curves (plot training and validation loss vs training size). Underfitting: both high. Overfitting: training low, validation high
- Cross-validation helps detect overfitting early by showing the gap between training and validation performance

### Q50: Explain the bias-variance tradeoff and its practical implications.
**Answer:**
- Bias: Error from erroneous assumptions in the learning algorithm. High bias leads to underfitting (misses relevant patterns)
- Variance: Error from sensitivity to small fluctuations in training data. High variance leads to overfitting (captures noise)
- Total expected error = Bias^2 + Variance + Irreducible error (inherent noise in data)
- Simple models (linear regression, small trees): High bias, low variance
- Complex models (deep trees, neural networks): Low bias, high variance
- Sweet spot: Model complex enough to capture the true pattern but not so complex it memorizes training noise
- Practical approach: Start simple, increase complexity until validation performance stops improving
- Ensembles (Random Forest, Gradient Boosting) are effective because they reduce variance (bagging) or bias (boosting)
- Regularization explicitly trades some bias for a larger reduction in variance

### Q51: What is cross-validation and why is it better than a single train-test split?
**Answer:**
- Cross-validation trains and evaluates the model multiple times on different subsets of the data
- K-fold CV: Split data into k folds, train on k-1, test on 1, rotate. Average the k scores
- Better because: Every data point is used for both training and testing. Reduces the variance of the performance estimate
- Single split can give misleading results if the test set happens to be easy or hard
- Stratified k-fold ensures class balance in each fold (important for imbalanced classification)
- Nested CV: Outer loop for performance estimation, inner loop for hyperparameter selection. Gives an unbiased estimate
- Time series requires special CV: rolling window or expanding window (never use future data for training)

### Q52: What questions should you ask when given an ML problem in an interview?
**Answer:**
- Problem definition: What is the target variable? Is this classification or regression? What is the business metric?
- Data: How much data is available? What features exist? Is there missing data? How is the data collected?
- Constraints: What is the latency requirement? Is the model interpretable? Are there fairness or regulatory constraints?
- Baseline: What is the current approach? What accuracy is acceptable? What random guessing performance would be?
- Evaluation: What evaluation metric is most appropriate? How will the model be deployed and monitored?
- Time: How often does the model need to be retrained? How quickly does performance need to degrade before retraining?
- These questions show maturity and practical ML thinking, which interviewers value highly
