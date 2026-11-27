# Teenage Engineering - detalles del render sobre el modelo SKP_SITIO.skp (SketchUp 2023)
# Usar SIEMPRE sobre una copia: borra las otras copias del local y oculta (no borra) lo reemplazado.
# Medidas en metros. Ingreso hacia +X; mirando desde el ingreso, izquierda = Y menor.
module TeenageDetalles
  extend self

  L_IN = 1.61; R_IN = 5.56          # caras interiores de los muros largos
  DEP = 0.27                        # revestimiento donde se hunden los nichos
  BACK = 4.48; FRONT = 14.12        # fondo y frente del salon
  CEIL = 3.55                       # cielorraso liso

  def piso(x)
    x > 12.53 ? 0.0 : x > 11.07 ? 0.19 : x > 9.01 ? 0.34 : 0.49
  end

  def p3(x, y, z)
    Geom::Point3d.new(x.m, y.m, z.m)
  end

  def mat(name, rgb, alpha = 1.0)
    m = @model.materials[name] || @model.materials.add(name)
    m.color = Sketchup::Color.new(*rgb)
    m.alpha = alpha
    m
  end

  def grupo(tag, name)
    g = @model.entities.add_group
    g.layer = @model.layers[tag] || @model.layers.add(tag)
    g.name = name
    g
  end

  # caja alineada a los ejes
  def box(parent, x0, x1, y0, y1, z0, z1, m)
    g = parent.entities.add_group
    f = g.entities.add_face(p3(x0, y0, z0), p3(x1, y0, z0), p3(x1, y1, z0), p3(x0, y1, z0))
    f.reverse! if f.normal.z < 0
    f.pushpull((z1 - z0).m)
    g.material = m
    g
  end

  # cilindro: centro, eje, radio y largo
  def cyl(parent, c, axis, r, len, m)
    g = parent.entities.add_group
    edges = g.entities.add_circle(p3(*c), Geom::Vector3d.new(*axis), r.m, 16)
    f = g.entities.add_face(edges)
    f.reverse! if f.normal % Geom::Vector3d.new(*axis) < 0
    f.pushpull(len.m)
    g.material = m
    g
  end

  # texto 3D apoyado en un plano vertical que mira hacia `mira` (:x, :ymas, :ymenos)
  def texto(parent, str, centro, alto, mira, m, bold = true)
    g = parent.entities.add_group
    g.entities.add_3d_text(str, TextAlignLeft, 'Arial', bold, false, alto.m, 0.2, 0, true, 0.008.m)
    bb = g.bounds
    xa, normal = case mira
                 when :x then [Geom::Vector3d.new(0, 1, 0), Geom::Vector3d.new(1, 0, 0)]
                 when :ymas then [Geom::Vector3d.new(-1, 0, 0), Geom::Vector3d.new(0, 1, 0)]
                 else [Geom::Vector3d.new(1, 0, 0), Geom::Vector3d.new(0, -1, 0)]
                 end
    t = Geom::Transformation.axes(p3(*centro), xa, Geom::Vector3d.new(0, 0, 1), normal)
    g.transform!(t * Geom::Transformation.translation([-bb.center.x, -bb.center.y, 0]))
    g.material = m
    g
  end

  # solo conserva el local principal y esconde lo que se reemplaza
  def preparar
    fuera = @model.entities.to_a.reject do |e|
      next false unless e.respond_to?(:bounds)
      c = e.bounds.center
      x = c.x.to_f * 0.0254; y = c.y.to_f * 0.0254
      (e.is_a?(Sketchup::Group) || e.is_a?(Sketchup::ComponentInstance)) && x > -1 && x < 17 && y > 1.2 && y < 6.2
    end
    @model.pages.to_a.each { |pg| @model.pages.erase(pg) }
    @model.entities.erase_entities(fuera)

    old = @model.layers['00_ANTERIOR (oculto)'] || @model.layers.add('00_ANTERIOR (oculto)')
    ocultos = 0
    @model.entities.grep(Sketchup::Group).to_a.concat(@model.entities.grep(Sketchup::ComponentInstance)).each do |e|
      b = e.bounds
      x0, y0, z0 = b.min.to_a.map { |v| v.to_f * 0.0254 }
      x1, y1, z1 = b.max.to_a.map { |v| v.to_f * 0.0254 }
      tag = e.layer.name
      modulo = (x1 - x0) < 0.45 && (y1 - y0) < 0.3 && (z1 - 2.3).abs < 0.05
      panel_viejo = z0 > 0.4 && (z1 - 2.3).abs < 0.05 && ((x1 - x0) < 0.05 || (y1 - y0) < 0.05)
      tecnico = ['Posibles Vigas', 'Inst. Aire', 'Incendio'].include?(tag) || (z0 > 3.2 && z1 <= 3.81)
      cad = tag == 'CAD'
      next unless modulo || panel_viejo || tecnico || cad
      e.layer = old
      ocultos += 1
    end
    old.visible = false
    ['CAD', 'Incendio', 'Inst. Aire', 'Posibles Vigas'].each { |n| @model.layers[n]&.visible = false }
    ocultos
  end

  # nichos en modulacion de onda: devuelve [x_centro, z_inferior, z_superior]
  def onda(xs, fase)
    xs.each_with_index.map do |x, i|
      a = (Math.sin(i * 0.95 + fase) + 0.35 * Math.sin(i * 2.3 + fase)) / 1.35
      alto = 1.55 + 0.45 * a
      centro = piso(x) + 1.30 + 0.06 * Math.cos(i * 0.95 + fase)
      [x, centro - alto / 2, centro + alto / 2]
    end
  end

  def muro_nichos(lado, x0, x1, nichos)
    g = grupo('R_Muros con nichos', "Muro nichos #{lado}")
    muro = lado == :izq ? L_IN : R_IN
    s = lado == :izq ? 1 : -1
    cara = muro + s * DEP
    e = g.entities
    piel = e.add_group
    f = piel.entities.add_face(p3(x0, cara, 0), p3(x1, cara, 0), p3(x1, cara, CEIL), p3(x0, cara, CEIL))
    nichos.each do |x, za, zb|
      h = piel.entities.add_face(p3(x - 0.18, cara, za), p3(x + 0.18, cara, za), p3(x + 0.18, cara, zb), p3(x - 0.18, cara, zb))
      h.erase!
    end
    f = piel.entities.grep(Sketchup::Face).max_by(&:area)
    hacia_muro = Geom::Vector3d.new(0, -s, 0)
    f.pushpull((f.normal % hacia_muro > 0 ? 1 : -1) * (DEP - 0.03).m)
    piel.material = @muro
    nichos.each_with_index do |(x, za, zb), i|
      fondo = muro + s * 0.03
      box(g, x - 0.18, x + 0.18, *[muro, fondo].minmax, za, zb, @metal)
      [x - 0.18, x + 0.165].each { |xx| box(g, xx, xx + 0.015, *[fondo, cara].minmax, za, zb, @metal) }
      [x - 0.145, x + 0.13].each { |xx| box(g, xx, xx + 0.015, *[fondo, fondo + s * 0.012].minmax, za + 0.04, zb - 0.04, @luz) }
      z = piso(x)
      [0.85, 1.20, 1.55].each_with_index do |h, k|
        zs = z + h
        next if zs < za + 0.08 || zs > zb - 0.2
        box(g, x - 0.165, x + 0.165, *[fondo, cara - s * 0.01].minmax, zs, zs + 0.012, @vidrio)
        producto(x, fondo + s * 0.11, zs + 0.012, s, i + k)
      end
    end
  end

  def producto(x, y, z, s, n)
    g = grupo('R_Productos', 'Producto')
    case n % 5
    when 0 # sintetizador
      box(g, x - 0.13, x + 0.13, y - 0.05, y + 0.05, z, z + 0.035, @blanco)
      6.times { |k| cyl(g, [x - 0.10 + k * 0.04, y + s * 0.02, z + 0.035], [0, 0, 1], 0.009, 0.012, [@negro, @naranja, @negro][k % 3]) }
    when 1 # calculadora de bolsillo, de pie
      box(g, x - 0.045, x + 0.045, y - 0.01, y + 0.01, z, z + 0.16, @negro)
      box(g, x - 0.035, x + 0.035, *[y + s * 0.01, y + s * 0.013].minmax, z + 0.10, z + 0.145, @metal)
    when 2 # auriculares
      [-0.075, 0.075].each { |dx| cyl(g, [x + dx - 0.02, y, z + 0.06], [1, 0, 0], 0.055, 0.04, @negro) }
      box(g, x - 0.08, x + 0.08, y - 0.012, y + 0.012, z + 0.15, z + 0.17, @negro)
      [-0.08, 0.065].each { |dx| box(g, x + dx, x + dx + 0.015, y - 0.01, y + 0.01, z + 0.09, z + 0.16, @negro) }
    when 3 # caja de producto
      box(g, x - 0.09, x + 0.09, y - 0.04, y + 0.04, z, z + 0.11, @naranja)
      texto(g, 'te', [x, y + s * 0.041, z + 0.055], 0.04, s > 0 ? :ymas : :ymenos, @negro)
    else # parlante
      box(g, x - 0.11, x + 0.11, y - 0.045, y + 0.045, z, z + 0.12, @metal)
      [-0.05, 0.05].each { |dx| cyl(g, [x + dx, y + s * 0.045, z + 0.06], [0, s, 0], 0.035, 0.008, @negro) }
    end
    g
  end

  def panel_ondas
    g = grupo('R_Panel de ondas', 'Panel de franjas naranjas')
    y = L_IN + DEP + 0.06
    box(g, 9.0, 10.0, L_IN, y, 0.34, CEIL, @metal)
    k = 0
    z = 0.55
    while z < 3.40
      a = 0.5 + 0.5 * Math.sin(k * 0.55) * Math.cos(k * 0.17)
      largo = 0.25 + 0.6 * a.abs
      cara = g.entities.add_group
      pts = [p3(9.5 - largo / 2, y + 0.012, z), p3(9.5 + largo / 2, y + 0.012, z + 0.07),
             p3(9.5 + largo / 2, y + 0.012, z + 0.105), p3(9.5 - largo / 2, y + 0.012, z + 0.035)]
      f = cara.entities.add_face(pts)
      f.pushpull((f.normal.y > 0 ? -1 : 1) * 0.012.m)
      cara.material = @naranja
      z += 0.115
      k += 1
    end
  end

  def franjas_piso
    g = grupo('R_Franjas de piso', 'Onda en el piso')
    [[1.92, 2.90], [4.28, 5.25]].each do |ya, yb|
      n = 0
      y = ya
      while y < yb - 0.05
        l = 0.18 + 0.42 * (Math.sin(n * 0.6) * Math.cos(n * 0.23)).abs
        f = g.entities.add_face(p3(10.45 - l / 2, y, 0.343), p3(10.45 - l / 2 + 0.03, y, 0.343),
                                p3(10.45 + l / 2 + 0.03, y + 0.05, 0.343), p3(10.45 + l / 2, y + 0.05, 0.343))
        f.reverse! if f.normal.z < 0
        f.material = @naranja
        f.back_material = @naranja
        f.edges.each { |ed| ed.hidden = true }
        y += 0.09
        n += 1
      end
    end
  end

  def isla_dj
    g = grupo('R_Isla DJ y caja', 'Consola DJ / caja')
    x = 11.075
    # frente liso retroiluminado, de borde a borde
    box(g, x, x + 0.035, 2.99, 4.19, 0.34, 1.29, @luz_naranja)
    # equipamiento sobre la consola
    [[3.07, 3.45], [3.73, 4.11]].each do |ya, yb|
      box(g, 10.62, 10.95, ya, yb, 1.29, 1.35, @negro)
      cyl(g, [10.78, (ya + yb) / 2, 1.35], [0, 0, 1], 0.13, 0.012, @metal)
      cyl(g, [10.78, (ya + yb) / 2, 1.362], [0, 0, 1], 0.025, 0.008, @naranja)
    end
    box(g, 10.65, 10.92, 3.48, 3.70, 1.29, 1.36, @blanco)
    8.times { |k| cyl(g, [10.70 + (k % 4) * 0.055, 3.53 + (k / 4) * 0.09, 1.36], [0, 0, 1], 0.012, 0.018, k == 3 ? @naranja : @negro) }
  end

  def cabinas
    z0 = 0.49
    [[6.95, '01'], [5.65, '02']].each do |xa, num|
      y0 = 3.055
      g = grupo('R_Cabinas deep testing', "Cabina deep testing #{num}")
      y1 = y0 + 1.07
      xb = xa + 1.05
      zt = z0 + 2.35
      box(g, xa, xb, y0, y1, z0, z0 + 0.06, @negro)
      box(g, xa, xb, y0, y1, zt - 0.14, zt, @negro)
      [[xa, y0], [xa, y1 - 0.05], [xb - 0.05, y0], [xb - 0.05, y1 - 0.05]].each { |x, y| box(g, x, x + 0.05, y, y + 0.05, z0, zt, @negro) }
      # fondo acustico, laterales y puerta de vidrio
      box(g, xa, xa + 0.04, y0 + 0.05, y1 - 0.05, z0 + 0.06, zt - 0.14, @acustico)
      9.times { |i| 3.times { |j| cyl(g, [xa + 0.04, y0 + 0.2 + j * 0.33, z0 + 0.3 + i * 0.2], [1, 0, 0], 0.05, 0.025, @negro) } }
      [y0 + 0.015, y1 - 0.025].each { |y| box(g, xa + 0.05, xb - 0.05, y, y + 0.01, z0 + 0.06, zt - 0.14, @vidrio) }
      box(g, xb - 0.03, xb - 0.018, y0 + 0.05, y1 - 0.05, z0 + 0.06, zt - 0.14, @vidrio)
      box(g, xb - 0.015, xb + 0.02, y1 - 0.14, y1 - 0.115, z0 + 0.85, z0 + 1.25, @metal)
      [y0 + 0.07, y1 - 0.09].each { |y| box(g, xa + 0.04, xa + 0.06, y, y + 0.02, z0 + 0.15, zt - 0.2, @luz_naranja) }
      # repisa de prueba a 1,05 m, equipo, auriculares y banqueta
      box(g, xa + 0.04, xa + 0.42, y0 + 0.12, y1 - 0.12, z0 + 1.02, z0 + 1.05, @naranja)
      equipo = producto(xa + 0.24, (y0 + y1) / 2, z0 + 1.05, 1, 0)
      cyl(g, [xa + 0.70, (y0 + y1) / 2, z0 + 0.06], [0, 0, 1], 0.025, 0.55, @metal)
      cyl(g, [xa + 0.70, (y0 + y1) / 2, z0 + 0.61], [0, 0, 1], 0.17, 0.05, @negro)
      texto(g, "deep testing #{num}", [xb + 0.003, (y0 + y1) / 2, zt - 0.07], 0.06, :x, @blanco)
      giro = Geom::Transformation.rotation(p3(xa + 0.525, (y0 + y1) / 2, 0), Geom::Vector3d.new(0, 0, 1), 90.degrees)
      g.transform!(giro)
      equipo.transform!(giro)
    end
  end

  def fondo_izquierdo
    g = grupo('R_Repisas fondo', 'Repisas de prueba')
    cara = L_IN + DEP
    [1.05, 1.40, 1.75].each_with_index do |h, k|
      z = 0.49 + h
      box(g, 6.2, 8.6, cara, cara + 0.2, z, z + 0.025, k.zero? ? @naranja : @metal)
      box(g, 6.2, 8.6, cara, cara + 0.01, z - 0.012, z, @luz)
      6.times { |i| producto(6.4 + i * 0.4, cara + 0.10, z + 0.025, 1, i + k * 2) }
    end
  end

  def cielorraso
    g = grupo('R_Cielorraso', 'Cielorraso liso con gargantas')
    ya = L_IN + DEP + 0.12
    yb = R_IN - DEP - 0.12
    box(g, BACK + 0.12, FRONT, ya, yb, CEIL, CEIL + 0.06, @blanco)
    l = grupo('R_Luces', 'Gargantas y rieles')
    box(l, BACK + 0.12, FRONT, L_IN + DEP, L_IN + DEP + 0.03, CEIL + 0.06, CEIL + 0.09, @luz)
    box(l, BACK + 0.12, FRONT, R_IN - DEP - 0.03, R_IN - DEP, CEIL + 0.06, CEIL + 0.09, @luz)
    box(l, BACK, BACK + 0.03, L_IN + DEP, R_IN - DEP, CEIL + 0.06, CEIL + 0.09, @luz)
    [2.75, 4.42].each do |y|
      box(l, 5.0, 13.8, y - 0.02, y + 0.02, CEIL - 0.035, CEIL, @negro)
      11.times do |i|
        x = 5.3 + i * 0.82
        cyl(l, [x, y, CEIL - 0.15], [0, 0, 1], 0.045, 0.115, @negro)
        cyl(l, [x, y, CEIL - 0.155], [0, 0, 1], 0.035, 0.005, @luz)
      end
    end
  end

  def onda_grafica(g, x, yc, z, ancho, alto, m)
    24.times do |i|
      h = alto * (0.2 + 0.8 * (Math.sin(i * 0.7) * Math.sin(i * 0.21 + 0.6)).abs)
      y = yc - ancho / 2 + i * ancho / 24
      box(g, x, x + 0.01, y, y + ancho / 60, z - h / 2, z + h / 2, m)
    end
  end

  # sector del personal: tabique con puerta escondida, deposito y banio
  def sector_tecnico
    g = grupo('R_Sector tecnico', 'Tabique con puerta escondida')
    z0 = 0.49
    box(g, BACK, BACK + 0.004, L_IN + DEP, 3.37, z0, CEIL, @muro)
    # tabique de 15 cm alineado con el muro existente; vano de 0,90 x 2,10
    box(g, 4.33, 4.484, 3.37, 4.05, z0, CEIL, @muro)
    box(g, 4.33, 4.484, 4.95, 5.56, z0, CEIL, @muro)
    box(g, 4.33, 4.484, 4.05, 4.95, z0 + 2.10, CEIL, @muro)
    puerta = grupo('R_Sector tecnico', 'Puerta escondida')
    box(puerta, 4.439, 4.484, 4.058, 4.942, z0 + 0.008, z0 + 2.092, @muro)
    box(puerta, 4.484, 4.488, 4.15, 4.17, z0 + 0.95, z0 + 1.15, @metal)

    d = grupo('R_Sector tecnico', 'Deposito - estanteria de stock')
    [2.40, 3.00, 3.60, 4.20].each { |x| box(d, x, x + 0.03, 3.47, 3.87, z0, z0 + 2.25, @negro) }
    [0.10, 0.55, 1.00, 1.45, 1.90].each_with_index do |h, n|
      box(d, 2.40, 4.23, 3.47, 3.87, z0 + h, z0 + h + 0.025, @metal)
      3.times do |i|
        x = 2.46 + i * 0.60
        alto = [0.34, 0.28, 0.30, 0.24, 0.22][n]
        [0.0, 0.27].each { |dx| box(d, x + dx, x + dx + 0.24, 3.52, 3.83, z0 + h + 0.025, z0 + h + 0.025 + alto, (i + n) % 3 == 0 ? @naranja : @blanco) }
      end
    end

    k = grupo('R_Sector tecnico', 'Deposito - lockers del personal')
    4.times do |i|
      2.times do |j|
        x = 2.38 + i * 0.22
        z = z0 + 0.10 + j * 0.90
        box(k, x, x + 0.21, 5.11, 5.56, z, z + 0.88, @blanco)
        box(k, x + 0.16, x + 0.175, 5.095, 5.11, z + 0.40, z + 0.50, @negro)
      end
    end

    t = grupo('R_Sector tecnico', 'Deposito - mesa de carga y reparacion')
    box(t, 3.32, 4.25, 5.01, 5.56, z0 + 0.86, z0 + 0.90, @naranja)
    box(t, 3.34, 3.78, 5.05, 5.54, z0 + 0.10, z0 + 0.86, @blanco)
    [4.19].each { |x| box(t, x, x + 0.04, 5.03, 5.07, z0, z0 + 0.86, @negro) }
    box(t, 3.32, 4.25, 5.32, 5.56, z0 + 1.40, z0 + 1.43, @metal)
    box(t, 3.32, 4.25, 5.545, 5.56, z0 + 1.00, z0 + 1.30, @acustico)
    box(t, 3.42, 3.72, 5.12, 5.34, z0 + 0.90, z0 + 0.94, @blanco)
    6.times { |i| box(t, 3.38 + i * 0.14, 3.47 + i * 0.14, 5.36, 5.50, z0 + 1.43, z0 + 1.59, @negro) }
    cyl(t, [4.05, 5.30, z0 + 0.90], [0, 0, 1], 0.012, 0.35, @metal)
    box(t, 3.98, 4.12, 5.20, 5.32, z0 + 1.23, z0 + 1.27, @negro)

    b = grupo('R_Sector tecnico', 'Banio del personal')
    box(b, 2.23, 2.31, 3.22, 4.15, z0, z0 + 2.4, @blanco)
    box(b, 2.23, 2.31, 4.95, 5.56, z0, z0 + 2.4, @blanco)
    box(b, 2.23, 2.31, 4.15, 4.95, z0 + 2.05, z0 + 2.4, @blanco)
    box(b, 2.245, 2.285, 4.155, 4.945, z0 + 0.01, z0 + 2.04, @metal)
    # inodoro y lavatorio
    box(b, 0.73, 0.93, 4.75, 5.15, z0 + 0.40, z0 + 0.80, @blanco)
    cyl(b, [1.17, 4.95, z0], [0, 0, 1], 0.17, 0.40, @blanco)
    box(b, 0.93, 1.17, 4.83, 5.07, z0, z0 + 0.38, @blanco)
    box(b, 0.73, 1.13, 3.55, 4.05, z0 + 0.80, z0 + 0.92, @blanco)
    cyl(b, [0.80, 3.80, z0 + 0.92], [0, 0, 1], 0.015, 0.22, @metal)
    box(b, 0.73, 0.745, 3.55, 4.05, z0 + 1.15, z0 + 1.85, @vidrio)
  end

  def marca
    g = grupo('R_Marca', 'Identidad Teenage Engineering')
    # cartel de fachada
    texto(g, 'teenage engineering', [FRONT + 0.025, 3.59, 3.45], 0.24, :x, @negro)
    onda_grafica(g, FRONT + 0.015, 3.59, 3.13, 1.6, 0.16, @naranja)
    # fondo, sobre las cabinas
    texto(g, 'teenage engineering', [BACK + 0.012, 3.59, 3.22], 0.17, :x, @negro)
    onda_grafica(g, BACK + 0.005, 3.59, 2.99, 1.4, 0.14, @naranja)
    # muros laterales, por encima de los nichos
    texto(g, 'teenage engineering.', [11.9, R_IN - DEP - 0.004, 3.02], 0.17, :ymenos, @negro)
    texto(g, 'small tools. big ideas.', [7.0, R_IN - DEP - 0.004, 3.02], 0.12, :ymenos, @naranja, false)
    texto(g, 'arquitectura que suena.', [12.0, L_IN + DEP + 0.004, 3.02], 0.13, :ymas, @negro)
    texto(g, 'try it. play it.', [7.4, L_IN + DEP + 0.004, 2.70], 0.12, :ymas, @naranja, false)
  end

  def escena(nombre, ojo, mira, fov, ocultas = [], persp = true, alto = nil)
    @model.layers.each { |l| l.visible = !(['00_ANTERIOR (oculto)', 'CAD', 'Incendio', 'Inst. Aire', 'Posibles Vigas'] + ocultas).include?(l.name) }
    arriba = nombre.start_with?('Planta') ? Geom::Vector3d.new(0, 1, 0) : Geom::Vector3d.new(0, 0, 1)
    cam = Sketchup::Camera.new(p3(*ojo), p3(*mira), arriba, persp)
    persp ? cam.fov = fov : cam.height = alto.m
    @model.active_view.camera = cam
    pg = @model.pages.add(nombre)
    pg.transition_time = 0
    @model.active_view.write_image(filename: File.join(@dir, "vista_#{nombre.downcase.tr(' ', '_')}.png"), width: 1920, height: 1080, antialias: true)
  end

  def run(salida)
    @dir = File.dirname(salida)
    @model = Sketchup.active_model
    @model.start_operation('Detalles Teenage', true)
    @model.active_entities.grep(Sketchup::SectionPlane).each(&:erase!)
    @muro = mat('TE microcemento', [192, 186, 176])
    @metal = mat('TE metal', [168, 166, 160])
    @luz = mat('TE luz calida', [255, 226, 170])
    @luz_naranja = mat('TE acrilico retroiluminado', [255, 138, 40])
    @naranja = mat('TE naranja', [255, 104, 40])
    @negro = mat('TE negro', [24, 24, 24])
    @blanco = mat('TE blanco', [236, 234, 228])
    @vidrio = mat('TE vidrio', [185, 215, 220], 0.28)
    @acustico = mat('TE panel acustico', [62, 60, 58])
    ocultos = preparar

    # ritmo de nichos: derecha completa; izquierda hasta el panel de ondas
    muro_nichos(:der, BACK, FRONT, onda((0..10).map { |i| 5.5 + i * 0.80 }, 0.0))
    muro_nichos(:izq, BACK, FRONT, onda((0..4).map { |i| 10.4 + i * 0.80 }, 1.9))
    panel_ondas
    franjas_piso
    isla_dj
    cabinas
    sector_tecnico
    fondo_izquierdo
    cielorraso
    marca
    @model.commit_operation

    @model.rendering_options['DisplaySectionPlanes'] = false
    @model.rendering_options['DisplaySectionCuts'] = false
    @model.shadow_info['DisplayShadows'] = false
    @model.shadow_info['UseSunForAllShading'] = true
    @model.shadow_info['Light'] = 45
    @model.shadow_info['Dark'] = 70
    escena('Fachada', [20.5, 3.59, 1.65], [10.0, 3.59, 1.75], 48)
    escena('Ingreso', [14.9, 3.59, 1.65], [5.0, 3.59, 1.55], 64)
    escena('Fondo cabinas', [9.4, 5.0, 2.15], [5.6, 3.3, 1.45], 72)
    escena('Puerta escondida', [6.0, 5.0, 2.0], [4.4, 4.2, 1.6], 78)
    escena('Lateral', [13.6, 2.35, 1.9], [8.6, 5.0, 1.45], 66)
    escena('Panel de ondas', [12.6, 4.7, 1.9], [8.8, 2.0, 1.6], 62)
    escena('Axonometrica', [22.0, -6.0, 13.0], [7.8, 3.6, 0.8], 30, ['R_Cielorraso', 'Techo', 'Cielorraso shopping', 'R_Luces'], false, 9.5)
    escena('Planta sector tecnico', [7.4, 3.59, 20.0], [7.4, 3.59, 0.0], 30, ['R_Cielorraso', 'Techo', 'Cielorraso shopping', 'R_Luces'], false, 8.6)
    escena('Consola DJ', [13.2, 2.5, 1.95], [10.6, 3.65, 0.9], 52)
    escena('Deposito stock', [4.2, 5.0, 2.15], [2.9, 3.6, 1.1], 92)
    escena('Deposito lockers', [4.15, 3.95, 2.15], [3.0, 5.4, 1.1], 92)
    escena('Planta deposito', [2.55, 4.39, 20.0], [2.55, 4.39, 0.0], 30, ['R_Cielorraso', 'Techo', 'Cielorraso shopping', 'R_Luces'], false, 2.9)
    @model.pages.selected_page = @model.pages['Ingreso']
    ok = @model.save(salida)
    "ok=#{ok} ocultos=#{ocultos} grupos=#{@model.entities.grep(Sketchup::Group).size}"
  end
end
