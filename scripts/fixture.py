"""Original geometric test fixture. No imported artwork or fonts."""
import json
from PIL import Image, ImageDraw


def make(folder):
    data = {'title':'巡游猫  /  V01','size':[840,960], 'states':['常态','眨眼'],
            'views':{'头部':[90,40,660,600],'眼部':[198,320,444,175],'吊牌':[310,585,220,220]},
            'layers':[]}
    ink, cream, white = '#22344d','#fff1d1','#fffcf0'
    mint,teal,red = '#79dec9','#299887','#ff7958'
    def part(name, x,y,w,h, draw,**kw):
        s=3
        im=Image.new('RGBA',(w*s,h*s))
        d=ImageDraw.Draw(im)
        def box(rect,fill,edge=None,width=0,r=0):
            d.rounded_rectangle(tuple(i*s for i in rect),r*s,fill,edge,width*s)
        def dot(rect,fill,edge=None,width=0):
            d.ellipse(tuple(i*s for i in rect),fill,edge,width*s)
        def line(p,fill,width):
            d.line([(a*s,b*s) for a,b in p],fill,width*s,joint='curve')
        def poly(p,fill):
            d.polygon([(a*s,b*s) for a,b in p],fill)
        draw(box,dot,line,poly)
        im.resize((w,h),Image.Resampling.LANCZOS).save(folder/(name+'.png'))
        data['layers'].append(dict(id=name,file=name+'.png',x=x,y=y,**kw))
    part('Tail',540,591,240,240,lambda b,d,l,p:[
        l([(10,210),(135,190),(192,106),(182,49)],ink,77),d((143,10,221,88),ink),
        l([(10,210),(135,190),(192,106),(182,49)],mint,55),d((155,22,209,76),mint)])
    part('Body',242,514,356,344,lambda b,d,l,p:[
        b((6,6,350,336),mint,ink,11,146),d((70,91,286,330),cream),
        b((51,257,169,340),white,ink,10,40),b((187,257,305,340),white,ink,10,40)])
    for side,x in [('R',143),('L',505)]:
        part('Ear_'+side,x,80,192,245,lambda b,d,l,p:[
            p([(6,230),(23,40),(43,17),(70,17),(185,165)],ink),
            p([(20,212),(35,44),(48,30),(64,30),(165,165)],mint),
            p([(44,178),(54,65),(134,165)],teal)])
        if side=='L':
            with Image.open(folder/'Ear_L.png') as im:
                flipped=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            flipped.save(folder/'Ear_L.png')
    part('Hood',110,170,620,460,lambda b,d,l,p:[
        b((5,5,615,455),teal,ink,12,212),b((17,17,603,419),mint,r=204),
        b((61,86,559,422),cream,ink,10,160),b((73,98,547,385),white,r=150),
        d((175,41,195,61),white),b((215,36,352,58),white,r=11)])
    part('Scarf',252,587,336,88,lambda b,d,l,p:[
        b((4,4,332,84),red,ink,10,39),b((42,23,111,37),'#ffc59f',r=7)])
    for side,x in [('R',232),('L',484)]:
        part('Eye_'+side,x,348,124,112,lambda b,d,l,p:[
            d((5,5,119,107),ink)],states=['常态'])
        # The default pose should match even in editors without the review mask.
        part('Iris_'+side,x+22,349,80,112,lambda b,d,l,p:[
            d((3,9,77,101),teal),d((12,12,69,88),ink),
            d((14,19,38,43),white),d((44,79,57,92),mint)],clip='Eye_'+side,states=['常态'])
        part('Blink_'+side,x,390,124,54,lambda b,d,l,p:[
            l([(11,38),(41,14),(83,14),(113,38)],ink,13)],states=['眨眼'])
        part('Blush_'+side,x+18,468,88,32,lambda b,d,l,p:[d((4,4,84,28),'#ffb29f')])
    part('Smile',351,425,138,80,lambda b,d,l,p:[
        l([(12,43),(26,57),(46,56),(69,33),(92,56),(112,57),(126,43)],ink,9),
        p([(49,13),(89,13),(69,37)],ink)])
    part('Badge',358,619,124,124,lambda b,d,l,p:[
        d((3,3,121,121),'#ffce60',ink,10),d((20,20,104,104),'#fff1a8'),
        p([(62,22),(73,51),(100,62),(73,73),(62,102),(51,73),(24,62),(51,51)],'#ff9a42')])
    (folder/'scene.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
