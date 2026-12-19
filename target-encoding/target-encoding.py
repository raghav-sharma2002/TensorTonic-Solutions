def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    idxs = []
    for i in categories:
        idx = []
        for j in range(len(categories)):
            if i == categories[j]:
                idx.append(j)
        idxs.append(idx)
    outs = []
    for i in idxs:
        k = 0
        for j in i:
            k+= targets[j]
        outs.append(k/len(i))
    return outs
        
            
        
                
            
            
            