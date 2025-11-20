from sklearn.datasets import load_wine
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split



wine = load_wine()

x, y = wine.data, wine.target

clf = DecisionTreeClassifier(max_depth=None)

clf = clf.fit(x, y)

rules = export_text(clf, feature_names=wine.feature_names)

print(rules)


print('score of the model:', clf.score(x, y))