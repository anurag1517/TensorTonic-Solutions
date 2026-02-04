def gini(labels):
    n=len(labels)
    if n==0:
        return 0
    p0=labels.count(0)/n
    p1=labels.count(1)/n
    return 1-(p0*p0+p1*p1)


def decision_tree_split(X,y):
    n=len(X)
    bestSplit=0         
    bestThreshold=0
    bestFeature=0

    giniParent=gini(y)

    for feature in range(len(X[0])):
        values=sorted(set(row[feature] for row in X))
        thresholds=[(values[i]+values[i+1])/2 for i in range(len(values)-1)]

        for threshold in thresholds:
            left=[]
            right=[]

            for i in range(n):
                if X[i][feature]<=threshold:
                    left.append(y[i])
                else:
                    right.append(y[i])

            weighted_gini=(len(left)/n)*gini(left)+(len(right)/n)*gini(right)
            giniGain=giniParent-weighted_gini

            if giniGain>bestSplit:
                bestSplit=giniGain
                bestFeature=feature
                bestThreshold=threshold

    return [bestFeature,bestThreshold]
