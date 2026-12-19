"""Texture-free thin panel joints on an existing material; no mesh edits."""

MARK = "panel_finish_v1"


def add_panel_finish(material, width=.82, height=.80, seam=.012):
    """Add a shallow procedural joint, preserving the material's base inputs."""
    if width <= seam * 6 or height <= seam * 6 or seam <= 0:
        raise ValueError("Panel size must be wider than its joints")
    if material.get(MARK):
        return False
    material.use_nodes = True
    tree = material.node_tree
    shader = next((n for n in tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if shader is None:
        raise ValueError("Need an existing Principled BSDF material")
    nodes, links = tree.nodes, tree.links
    frame = nodes.new("NodeFrame")
    frame.label = "灰墙分格 · 原色保留"
    frame.name = MARK

    def node(kind, label, x, y):
        n = nodes.new(kind)
        n.parent, n.location, n.label = frame, (x,y), label
        return n

    def set_input(n, index, value):
        if isinstance(value, (float,int,tuple,list)):
            n.inputs[index].default_value = value
        else:
            links.new(value,n.inputs[index])

    def scalar(op, a, b=None, c=None, loc=(0,0)):
        n = node("ShaderNodeMath", op, *loc)
        n.operation = op
        for i,v in enumerate((a,b,c)):
            if v is not None:
                set_input(n,i,v)
        return n.outputs[0]

    def vector(op, a, b=None, loc=(0,0)):
        n = node("ShaderNodeVectorMath", op, *loc)
        n.operation = op
        for i,v in enumerate((a,b)):
            if v is not None:
                set_input(n,i,v)
        return n.outputs["Value" if op=="DOT_PRODUCT" else "Vector"]

    g = node("ShaderNodeNewGeometry","实际饰面",0,0)
    pos = g.outputs["Position"]
    normal = g.outputs["Normal"]
    separate = node("ShaderNodeSeparateXYZ","世界高度",220,-260)
    links.new(pos,separate.inputs[0])
    side = vector("CROSS_PRODUCT",normal,(0.,0.,1.),loc=(215,0))
    side = vector("NORMALIZE",side,loc=(435,0))
    x = vector("DOT_PRODUCT",pos,side,loc=(650,0))
    nz = scalar("ABSOLUTE",vector("DOT_PRODUCT",normal,(0.,0.,1.),loc=(210,-535)),loc=(435,-535))
    vertical = scalar("LESS_THAN",nz,.25,loc=(650,-535))

    def groove(coord, period, y):
        q=scalar("MULTIPLY_ADD",coord,1/period,.5,loc=(865,y))
        q=scalar("FRACT",q,loc=(1060,y))
        q=scalar("SUBTRACT",q,.5,loc=(1255,y))
        q=scalar("ABSOLUTE",q,loc=(1445,y))
        n=node("ShaderNodeMapRange","窄凹缝",1640,y)
        n.interpolation_type="SMOOTHSTEP"
        n.clamp=True
        set_input(n,0,q)
        set_input(n,1,seam*.3/period)
        set_input(n,2,seam*.75/period)
        set_input(n,3,1.)
        set_input(n,4,0.)
        return n.outputs[0]

    all_seams=scalar("MAXIMUM",groove(x,width,0),groove(separate.outputs["Z"],height,-265),loc=(1830,0))
    all_seams=scalar("MULTIPLY",all_seams,vertical,loc=(2020,0))
    tone=scalar("MULTIPLY_ADD",all_seams,-.35,1.,loc=(2200,0))
    base=shader.inputs["Base Color"]
    pigment=node("ShaderNodeMixRGB","原灰色 + 暗缝",2400,0)
    pigment.blend_type="MULTIPLY"
    pigment.inputs[0].default_value=1.
    if base.is_linked:
        links.new(base.links[0].from_socket,pigment.inputs[1])
    else:
        pigment.inputs[1].default_value=base.default_value
    links.new(tone,pigment.inputs[2])
    links.new(pigment.outputs[0],base)
    relief=node("ShaderNodeBump","浅刻缝",2400,-235)
    relief.inputs["Strength"].default_value=.22
    relief.inputs["Distance"].default_value=.012
    links.new(tone,relief.inputs["Height"])
    dest=shader.inputs["Normal"]
    if dest.is_linked:
        links.new(dest.links[0].from_socket,relief.inputs["Normal"])
    links.new(relief.outputs["Normal"],dest)
    material[MARK] = True
    return True
