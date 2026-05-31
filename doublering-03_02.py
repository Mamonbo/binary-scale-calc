import pysvg.structure
import pysvg.shape
import pysvg.builders
import pysvg.text

import math

tick_list=[]
bold_tick_list=[]
digit=4
c_radius=250
t_height=27

#making coord data
#python's built-in float() assumes decimal
#so DIY
# 1 and 1.001, 1.010, 1.011, 1.100 ... 1.111
tick_label=[]
tick_x=[]
tick_y=[]

# inner ring: 1..length (15)
inner_length=15
for idx in range(1,inner_length+1):
    if idx%2==1:
        tmp_lst=[]
        x=idx
        while x<=inner_length:
            tmp_lst.append(x)
            x=x*2

        tick_x.append(tmp_lst)


for x in tick_x:
    tick_y.append(math.log2(x[0]))

print(tick_x)
print(tick_y)

#exit(0)

svg=pysvg.structure.Svg(width=800,height=800)
style_gondict = {'stroke':'black','fill':'none','stroke-width':'3'}
style_gondict_light = {'stroke':'black','fill':'none','stroke-width':'2'}
style_Blinedict= {'stroke':'black','stroke-width':'6'}
style_linedict= {'stroke':'black','stroke-width':'3'}
#style_textdict= {'font':'30px sans-serif','text-align':'center'}
style_textdict= {'font':'30px sans-serif','text-anchor':'middle'}

style_gon=pysvg.builders.StyleBuilder(style_gondict)
style_gon_light=pysvg.builders.StyleBuilder(style_gondict_light)
style_Bline=pysvg.builders.StyleBuilder(style_Blinedict)
style_line=pysvg.builders.StyleBuilder(style_linedict)
style_text=pysvg.builders.StyleBuilder(style_textdict)

circle=pysvg.shape.Circle(cx=400,cy=400,r=c_radius)
circle.set_style(style_gon.getStyle())
svg.addElement(circle)

#ticks
for idx in range(0,len(tick_x)):
    # clock-wise and screen axis
    line_x1=400+(c_radius+t_height/2)*math.sin(math.tau*tick_y[idx])
    line_y1=400-(c_radius+t_height/2)*math.cos(math.tau*tick_y[idx])
    line_x2=400+(c_radius)*math.sin(math.tau*tick_y[idx])
    line_y2=400-(c_radius)*math.cos(math.tau*tick_y[idx])

    line=pysvg.shape.Line(x1=line_x1,y1=line_y1,x2=line_x2,y2=line_y2)
    line.set_style(style_line.getStyle())
    svg.addElement(line)

    #text
    for idy in range(0,len(tick_x[idx])):
        if tick_x[idx][idy] in [1,2]:
            continue
        text_x=400+(c_radius-t_height*(math.log2(tick_x[idx][idy])//1))*math.sin(math.tau*tick_y[idx])
        text_y=400-(c_radius-t_height*(math.log2(tick_x[idx][idy])//1))*math.cos(math.tau*tick_y[idx])
        #rotate in SVG is in degrees
        rotatestr='rotate({},{},{})'.format(360*tick_y[idx],text_x,text_y)
        text=pysvg.text.Text(x=text_x,y=text_y,transform=rotatestr,content=tick_x[idx][idy])
        text.set_style(style_text.getStyle())
        svg.addElement(text)

#inner-er ring
for idx in range(0,3):
    circle=pysvg.shape.Circle(cx=400,cy=400,r=c_radius-(idx+1)*t_height)
    circle.set_style(style_gon_light.getStyle())
    svg.addElement(circle)


#outer ring (12 ticks evenly)
c_radius_outer=250+50
circle2=pysvg.shape.Circle(cx=400,cy=400,r=c_radius_outer)
circle2.set_style(style_gon.getStyle())
svg.addElement(circle2)

outer_offset=-1/6
#ticks
tick_label2=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
tick_x2=list(range(0,12))
tick_y2=[]

for num in tick_x2:
    tick_y2.append(num/len(tick_x2)+outer_offset)

for idx in range(0,len(tick_label2)):
    # clock-wise and screen axis
    line_x1=400+(c_radius_outer-t_height/2)*math.sin(math.tau*tick_y2[idx])
    line_y1=400-(c_radius_outer-t_height/2)*math.cos(math.tau*tick_y2[idx])
    line_x2=400+(c_radius_outer)*math.sin(math.tau*tick_y2[idx])
    line_y2=400-(c_radius_outer)*math.cos(math.tau*tick_y2[idx])

    line=pysvg.shape.Line(x1=line_x1,y1=line_y1,x2=line_x2,y2=line_y2)
    line.set_style(style_line.getStyle())
    svg.addElement(line)

    text_r=c_radius_outer+t_height/2+(40 if '#' in tick_label2[idx] else 0)
    text_x=400+text_r*math.sin(math.tau*tick_y2[idx])
    text_y=400-text_r*math.cos(math.tau*tick_y2[idx])
    #rotate in SVG is in degrees
    rotatestr='rotate({},{},{})'.format(360*tick_y2[idx],text_x,text_y)
    text=pysvg.text.Text(x=text_x,y=text_y,transform=rotatestr,content=tick_label2[idx])
    text.set_style(style_text.getStyle())
    svg.addElement(text)

svg.save('scale2_rot.svg')
