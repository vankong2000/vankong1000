import random
HAIR=['spiky','curly','straight','short','long','swept']; OUTFITS=['hoodie','tshirt','jacket','coat']
PALETTES=[{'skin':'#F2B99A','hair':'#16BDE0','clothes':'#17191F'},{'skin':'#A96F50','hair':'#202020','clothes':'#E14B4B'},{'skin':'#E7C49A','hair':'#F0C34A','clothes':'#3355AA'}]
def generate_character(seed,name='Character'):
 r=random.Random(seed); return {'id':f'char_{seed}','name':name,'seed':seed,'style':'stylized_3d','proportions':{'head':round(r.uniform(.9,1.2),3),'body':round(r.uniform(.85,1.15),3),'height':round(r.uniform(1.5,2.1),3)},'hair':r.choice(HAIR),'outfit':r.choice(OUTFITS),'colors':r.choice(PALETTES),'face':{'eyes':'large_oval','brows':'expressive','mouth':'viseme_ready'},'rig_profile':'humanoid_basic'}