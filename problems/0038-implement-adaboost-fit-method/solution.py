import numpy as np
import math

def adaboost_fit(X, y, n_clf):
    n_samples, n_features = np.shape(X)
    w = np.full(n_samples, (1 / n_samples))
    clfs = []

    for d in range(n_clf):
        error=999
        entry={
            "polarity": 1,
            "threshold": 0,
            "feature_index": 0,
            "alpha": 0
        }
        best=[]
        for column in range(n_features):
            feat=X[:,column]
            thresh=np.unique(feat)
            for val in thresh:
                pol=1
                e=0
                h=np.where(feat>=val, 1, -1)
                w/=np.sum(w)
                for num in range(len(h)):
                    if h[num]!=y[num]:
                        e+=w[num]
                if e>0.5:
                    pol=-1
                    e=1-e
                a=.5*math.log((1-e+1e-10)/(e+10**-10))
                if e<error:
                    error=e
                    entry["polarity"]=pol
                    entry["threshold"]=val
                    entry["feature_index"]=column
                    entry["alpha"]=a
                    best=h
        clfs.append(entry)
        for num in range(len(best)):
            w[num]*=math.exp(-entry["alpha"]*y[num]*best[num])
    return clfs
    