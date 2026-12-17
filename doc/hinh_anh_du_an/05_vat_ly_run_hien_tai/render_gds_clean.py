"""KLayout batch renderer for two focused views of the current GDSII."""
import pya

view=pya.LayoutView()
view.load_layout(input)
view.max_hier()
mode=globals().get('mode','overview')
for layer in view.each_layer():
    number,datatype=layer.source_layer,layer.source_datatype
    if mode=='overview':
        layer.visible=(number in (68,69,70,71,72) and datatype==20) or number==235
    else:
        layer.visible=(number in (65,66,67,68,69,70) and datatype in (20,44))
view.zoom_fit()
if mode=='detail':
    box=view.box();center=box.center();factor=0.11
    view.zoom_box(pya.DBox(center.x-box.width()*factor/2,
                            center.y-box.height()*factor/2,
                            center.x+box.width()*factor/2,
                            center.y+box.height()*factor/2))
view.save_image(output,1800,1600)
