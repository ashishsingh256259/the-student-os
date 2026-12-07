"""Educational synthetic regression baseline; not a real student prediction system."""
from statistics import mean

def fit(xs, ys):
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError('Need matching training examples')
    mx,my=mean(xs),mean(ys)
    denominator=sum((x-mx)**2 for x in xs)
    if not denominator: raise ValueError('Training feature must vary')
    slope=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/denominator
    return my-slope*mx,slope

def mae(y,p):
    if not y or len(y)!=len(p): raise ValueError('Need matching evaluation data')
    return mean(abs(a-b) for a,b in zip(y,p))

if __name__=='__main__':
    # Fictional data, fixed train/test split for demonstration only.
    x_train=[1,2,3,4,5,6]; y_train=[32,41,49,58,68,74]
    x_test=[2.5,4.5,6.5]; y_test=[45,61,80]
    intercept,slope=fit(x_train,y_train)
    predictions=[intercept+slope*x for x in x_test]
    baseline=[mean(y_train)]*len(y_test)
    assert fit([1,2,3],[2,4,6])==(0,2)
    assert mae([1,3],[2,3])==0.5
    print('Regression MAE:',round(mae(y_test,predictions),2))
    print('Mean baseline MAE:',round(mae(y_test,baseline),2))
    print('Self-tests passed. Tiny synthetic data cannot establish real-world accuracy.')
