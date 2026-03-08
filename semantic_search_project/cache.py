import numpy as np

class SemanticCache:

    def __init__(self):
        self.cache = []
        self.hit = 0
        self.miss = 0

    def cosine(self,a,b):
        return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))

    def search(self,query_embedding):

        for item in self.cache:

            sim = self.cosine(query_embedding,item["embedding"])

            if sim > 0.85:
                self.hit += 1
                return True,item,sim

        self.miss += 1
        return False,None,0

    def add(self,query,embedding,result):

        self.cache.append({
            "query":query,
            "embedding":embedding,
            "result":result
        })

    def stats(self):

        return {
            "total_entries":len(self.cache),
            "hit_count":self.hit,
            "miss_count":self.miss
        }

    def clear(self):

        self.cache=[]
        self.hit=0
        self.miss=0