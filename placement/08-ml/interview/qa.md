# ML Interview Questions & Answers

## Q1: Explain bias-variance tradeoff
**A**: High bias = underfitting (too simple model). High variance = overfitting (too complex). Goal: find the sweet spot. Use cross-validation to detect.

## Q2: How does gradient descent work?
**A**: Iteratively move parameters in direction of steepest descent of loss function. Learning rate controls step size. Types: Batch GD (all data), SGD (one sample), Mini-batch (batch).

## Q3: What's the difference between L1 and L2 regularization?
**A**: L1 (Lasso) adds |w| penalty → sparse weights (feature selection). L2 (Ridge) adds w² penalty → small but non-zero weights. Elastic Net combines both.

## Q4: Explain decision tree splitting criteria
**A**: Gini impurity = 1 - sum(p²). Entropy = -sum(p * log(p)). Information gain = parent impurity - weighted child impurities. Pick split with highest gain.

## Q5: What is the kernel trick in SVM?
**A**: Map data to higher dimension without computing the transformation explicitly. Common kernels: RBF (Gaussian), polynomial, sigmoid. Enables non-linear decision boundaries.

## Q6: How do you handle imbalanced data?
**A**: Resampling (SMOTE, undersampling), class weights, anomaly detection algorithms, synthetic data generation, eval with precision/recall/F1 (not accuracy).

## Q7: What evaluation metrics would you use for classification?
**A**: Accuracy, precision, recall, F1-score, ROC-AUC, log loss, confusion matrix. For imbalanced: precision-recall curve, balanced accuracy.

## Q8: Explain ensemble methods
**A**: Bagging (Random Forest) — train models in parallel on bootstrap samples, average predictions. Boosting (XGBoost) — train sequentially, each model corrects previous errors. Stacking — train meta-model on base model outputs.

## Q9: What is cross-validation and why use it?
**A**: Split data into k folds, train on k-1, test on 1, repeat k times. More reliable than single train/test split. Common: k=5 or k=10. Stratified CV preserves class distribution.

## Q10: How do you detect and handle outliers?
**A**: Detection: Z-score (>3), IQR (Q1-1.5*IQR, Q3+1.5*IQR), DBSCAN, Isolation Forest. Handling: remove, cap/floor, transform (log), treat separately.

## Practice Checklist
- [ ] Can explain each algorithm from scratch
- [ ] Can write the math for loss functions
- [ ] Can discuss tradeoffs between algorithms
- [ ] Can design an ML system for a given problem
