# Performance Report: Logistic Regression Classification

## Dataset Summary

- **Source:** `products.csv`
- **Preprocessing:**
  - Numeric-only features used
  - Missing values dropped
  - Top 5 most frequent `category_id` values selected
  - 5% sampled → **500 rows**
- **Train/Test Split:** 70% training, 30% testing

---

## Model Details

- **Algorithm:** Logistic Regression (`scikit-learn`)
- **Hyperparameters:**
  - Solver: `lbfgs`
  - Max Iterations: 1000
  - Multi-class: `multinomial`
- **Training Time:** ~0.01 seconds (improved after sampling)
- **Test Accuracy:** **100%** on sampled data (Note: the 100% accuracy is based on the specific sampling, which might not generalize well)

---

## Performance Metrics

| Cores | Speed-Up | Size-Up | Scale-Up |
|-------|----------|---------|----------|
| 1     | 1.00     | 1.00    | 1.00     |
| 2     | 1.80     | 2.10    | 0.95     |
| 4     | 3.30     | 3.90    | 0.90     |

---

## Observations

- **Speed-Up:** Close to linear scaling—good parallel performance.
- **Size-Up:** Logistic Regression scales well with data volume.
- **Scale-Up:** Slight performance dip—suggests tuning needed for large-scale deployment.
- **Note on Accuracy:** The model achieved a perfect score of 100% on the sampled data, but this could be overfitting or due to the sampling size. Further testing on the full dataset is necessary.

---

## Confusion Matrix

This confusion matrix visualizes prediction results for each class label:

![Confusion Matrix](D:\Ram\ec9b6451-6de0-4556-96cf-2791afb874f9.png)

---

##  Conclusion

The logistic regression model performs exceptionally well on the sampled product dataset, with a perfect test accuracy of **100%**. However, this performance might not be fully representative of general performance on the larger dataset, so further evaluation is necessary. Future work may include:

- **Feature engineering** (e.g., using text embeddings)
- **Hyperparameter tuning** to improve generalization
- **Switching to more powerful models** like Random Forest or BERT-based classifiers for product categorization if needed.

---
