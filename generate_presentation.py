import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation(out_path):
    prs = Presentation()
    # 16:9 widescreen layout
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Professional academic color palette
    NAVY = RGBColor(15, 23, 42)       # Slate 900
    BLUE = RGBColor(37, 99, 235)      # Blue 600
    SLATE = RGBColor(71, 85, 105)     # Slate 600
    LIGHT_BG = RGBColor(248, 250, 252)# Slate 50
    WHITE = RGBColor(255, 255, 255)
    BORDER_COL = RGBColor(226, 232, 240)
    DARK_BLUE = RGBColor(30, 58, 138)
    GREEN = RGBColor(16, 185, 129)

    def set_slide_background(slide, color):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_card(slide, left, top, width, height, bg_color=WHITE, border_color=BORDER_COL):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
        return shape

    def add_slide_header(slide, title, category="DEEPSATVISION — SOFT COMPUTING & AI"):
        # Category tag
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11), Inches(0.35))
        tf = tx_box.text_frame
        tf.word_wrap = True
        p_cat = tf.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.name = "Calibri"
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = BLUE

        # Main Title
        p_title = tf.add_paragraph()
        p_title.text = title
        p_title.font.name = "Calibri"
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = NAVY
        p_title.space_before = Pt(3)

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1, LIGHT_BG)
    
    # Large Hero Card
    hero = add_card(s1, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9), bg_color=WHITE, border_color=BORDER_COL)
    
    # University Header Text
    tb1 = s1.shapes.add_textbox(Inches(1.2), Inches(1.1), Inches(10.9), Inches(1.0))
    tf1 = tb1.text_frame
    p1 = tf1.paragraphs[0]
    p1.text = "AMITY UNIVERSITY UTTAR PRADESH, NOIDA"
    p1.font.name = "Calibri"
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = BLUE
    
    p2 = tf1.add_paragraph()
    p2.text = "Amity School of Engineering and Technology | Department of Computer Science & Engineering"
    p2.font.name = "Calibri"
    p2.font.size = Pt(10)
    p2.font.color.rgb = SLATE

    # Project Title
    tb_title = s1.shapes.add_textbox(Inches(1.2), Inches(2.1), Inches(10.9), Inches(1.8))
    tf_title = tb_title.text_frame
    tf_title.word_wrap = True
    p_t = tf_title.paragraphs[0]
    p_t.text = "DeepSatVision: AI-Based Land Use Classification from Sentinel-2 Images"
    p_t.font.name = "Calibri"
    p_t.font.size = Pt(28)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY

    p_sub = tf_title.add_paragraph()
    p_sub.text = "A Comparative Neural Study: Baseline CNN vs. From-Scratch ResNet-18 on EuroSAT"
    p_sub.font.name = "Calibri"
    p_sub.font.size = Pt(14)
    p_sub.font.color.rgb = BLUE
    p_sub.space_before = Pt(8)

    # Soft Computing Alignment Banner inside hero
    add_card(s1, Inches(1.2), Inches(3.9), Inches(10.9), Inches(0.8), bg_color=LIGHT_BG, border_color=BLUE)
    tb_sc = s1.shapes.add_textbox(Inches(1.3), Inches(3.95), Inches(10.7), Inches(0.7))
    tf_sc = tb_sc.text_frame
    p_sc1 = tf_sc.paragraphs[0]
    p_sc1.text = "SOFT COMPUTING COURSE EMBEDDING: MODULE 2 — NEURAL NETWORKS & BACKPROPAGATION"
    p_sc1.font.name = "Calibri"
    p_sc1.font.size = Pt(10)
    p_sc1.font.bold = True
    p_sc1.font.color.rgb = DARK_BLUE
    p_sc2 = tf_sc.add_paragraph()
    p_sc2.text = "Demonstrating tolerance for imprecision & uncertainty in satellite scenes using gradient descent optimization & Softmax probabilistic membership."
    p_sc2.font.name = "Calibri"
    p_sc2.font.size = Pt(9.5)
    p_sc2.font.color.rgb = SLATE

    # Metadata columns (Students & Guide)
    tb_meta = s1.shapes.add_textbox(Inches(1.2), Inches(5.0), Inches(5.2), Inches(1.4))
    tf_meta = tb_meta.text_frame
    pm1 = tf_meta.paragraphs[0]
    pm1.text = "STUDENT RESEARCHERS:"
    pm1.font.name = "Calibri"
    pm1.font.size = Pt(9.5)
    pm1.font.bold = True
    pm1.font.color.rgb = NAVY
    pm2 = tf_meta.add_paragraph()
    pm2.text = "• Farhan Ahmed Siddique (B.Tech CSE - Data Science, Sem VII)\n• Adesh Pal (B.Tech CSE - Data Science, Sem VII)"
    pm2.font.name = "Calibri"
    pm2.font.size = Pt(9.5)
    pm2.font.color.rgb = SLATE

    tb_guide = s1.shapes.add_textbox(Inches(7.0), Inches(5.0), Inches(5.1), Inches(1.4))
    tf_guide = tb_guide.text_frame
    pg1 = tf_guide.paragraphs[0]
    pg1.text = "UNDER THE SUPERVISION OF:"
    pg1.font.name = "Calibri"
    pg1.font.size = Pt(9.5)
    pg1.font.bold = True
    pg1.font.color.rgb = NAVY
    pg2 = tf_guide.add_paragraph()
    pg2.text = "• Dr Aakanshi Gupta\nAssistant Professor-III, Dept. of Computer Science & Engineering\nAmity School of Engineering and Technology"
    pg2.font.name = "Calibri"
    pg2.font.size = Pt(9.5)
    pg2.font.color.rgb = SLATE

    # =========================================================================
    # SLIDE 2: SOFT COMPUTING MAPPING & PROBLEM STATEMENT
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2, LIGHT_BG)
    add_slide_header(s2, "Soft Computing Foundations: Why Hard Computing Fails on Satellite Data")

    # Card 1: Hard vs Soft
    add_card(s2, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb_c1 = s2.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True
    p = tf_c1.paragraphs[0]
    p.text = "1. Hard vs. Soft Computing in Satellite Imagery"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY
    
    p = tf_c1.add_paragraph()
    p.text = "• Hard Computing Deficiencies:\n  Requires precise mathematical models and crisp binary logic. In satellite imagery, atmospheric noise, shadow occlusions, and mixed pixels make rigid if-else classification fail."
    p.font.size = Pt(10)
    p.font.color.rgb = SLATE
    p.space_before = Pt(8)

    p = tf_c1.add_paragraph()
    p.text = "• Soft Computing Principle:\n  Exploits tolerance for imprecision, uncertainty, and partial truth (Zadeh's principle) to achieve computational tractability and high robustness."
    p.font.size = Pt(10)
    p.font.color.rgb = SLATE
    p.space_before = Pt(8)

    p = tf_c1.add_paragraph()
    p.text = "• Continuous Class Boundaries:\n  Natural terrain transitions gradually (e.g., permanent vineyards vs. wild herbaceous vegetation). Neural Softmax outputs approximate fuzzy membership functions."
    p.font.size = Pt(10)
    p.font.color.rgb = SLATE
    p.space_before = Pt(8)

    # Card 2: Syllabus Matrix
    add_card(s2, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb_c2 = s2.shapes.add_textbox(Inches(7.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True
    p = tf_c2.paragraphs[0]
    p.text = "2. Direct Amizone Syllabus Mapping"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    modules = [
        ("Module 1: Soft vs. Hard Computing", "Handling imprecise satellite spectral reflectance without hand-crafted brittle rules."),
        ("Module 2: Neural Networks & Backprop (25%)", "Deep multi-layer architectures (CNN & ResNet-18) trained via backpropagation, Adam learning rate adaptation, and loss convergence."),
        ("Module 3: Fuzzy / Probabilistic Decisions", "Softmax head outputs continuous [0, 1] class probabilities instead of crisp binary outputs, modeling ground truth uncertainty."),
        ("Module 5: Sequential Hybrid Architecture", "Tensor standardization pipeline + Convolutional feature learning + Probabilistic classification head.")
    ]
    for m_title, m_desc in modules:
        p = tf_c2.add_paragraph()
        p.text = f"• {m_title}:\n  {m_desc}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = SLATE
        p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 3: DATASET & PREPROCESSING PIPELINE
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3, LIGHT_BG)
    add_slide_header(s3, "EuroSAT Benchmark Dataset & Statistical Normalization")

    # Top KPI Cards
    kpis = [
        ("Total Images", "27,000", "Sentinel-2 MSI"),
        ("Tile Dimensions", "64 × 64 × 3", "10m GSD (640m × 640m)"),
        ("Land Cover Classes", "10 Classes", "EuroSAT Benchmark"),
        ("Stratified Split", "70 / 20 / 10", "18,900 / 5,400 / 2,700")
    ]
    for idx, (k_title, k_val, k_sub) in enumerate(kpis):
        x = Inches(0.8 + idx * 3.0)
        add_card(s3, x, Inches(1.4), Inches(2.733), Inches(1.3))
        tb_k = s3.shapes.add_textbox(x + Inches(0.15), Inches(1.45), Inches(2.4), Inches(1.1))
        tf_k = tb_k.text_frame
        p = tf_k.paragraphs[0]
        p.text = k_title.upper()
        p.font.name = "Calibri"
        p.font.size = Pt(8.5)
        p.font.bold = True
        p.font.color.rgb = BLUE
        p = tf_k.add_paragraph()
        p.text = k_val
        p.font.name = "Calibri"
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p = tf_k.add_paragraph()
        p.text = k_sub
        p.font.name = "Calibri"
        p.font.size = Pt(8)
        p.font.color.rgb = SLATE

    # Left Card: Normalization
    add_card(s3, Inches(0.8), Inches(3.0), Inches(5.7), Inches(3.8))
    tb_norm = s3.shapes.add_textbox(Inches(1.0), Inches(3.1), Inches(5.3), Inches(3.5))
    tf_norm = tb_norm.text_frame
    tf_norm.word_wrap = True
    p = tf_norm.paragraphs[0]
    p.text = "Mathematical Z-Score Standardization"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    p = tf_norm.add_paragraph()
    p.text = "To eliminate uneven atmospheric illumination gradients across swaths, we compute per-channel standardization:"
    p.font.size = Pt(9.5)
    p.font.color.rgb = SLATE
    p.space_before = Pt(4)

    p = tf_norm.add_paragraph()
    p.text = "Z = ((Image / 255.0) - Channel_Mean) / Channel_StdDev"
    p.font.name = "Consolas"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE
    p.space_before = Pt(6)

    p = tf_norm.add_paragraph()
    p.text = "• Red (Band 4):   Mean = 0.3484 | StdDev = 0.2102\n• Green (Band 3): Mean = 0.3824 | StdDev = 0.1413\n• Blue (Band 2):  Mean = 0.4085 | StdDev = 0.1186"
    p.font.size = Pt(9.5)
    p.font.color.rgb = SLATE
    p.space_before = Pt(6)

    p = tf_norm.add_paragraph()
    p.text = "Prevents vanishing/exploding gradients during backpropagation by ensuring inputs have zero mean and unit variance."
    p.font.size = Pt(9)
    p.font.color.rgb = GREEN
    p.space_before = Pt(6)

    # Right Card: Augmentation & Pipeline
    add_card(s3, Inches(6.8), Inches(3.0), Inches(5.7), Inches(3.8))
    tb_aug = s3.shapes.add_textbox(Inches(7.0), Inches(3.1), Inches(5.3), Inches(3.5))
    tf_aug = tb_aug.text_frame
    tf_aug.word_wrap = True
    p = tf_aug.paragraphs[0]
    p.text = "tf.data High-Performance Pipeline"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    steps = [
        ("Nadir Invariance Augmentation", "Random Horizontal Flip (p=0.5), Vertical Flip (p=0.5), Random Rotation ±18° (applied strictly to training data). Satellite scenes possess natural rotational symmetry."),
        ("Multi-Threaded Mapping", "num_parallel_calls = tf.data.AUTOTUNE spawns asynchronous background CPU workers for parallel JPEG decoding and resizing."),
        ("Asynchronous Prefetching", "dataset.prefetch(AUTOTUNE) overlaps GPU backpropagation on batch N with CPU disk read of batch N+1, achieving zero hardware starvation.")
    ]
    for s_t, s_d in steps:
        p = tf_aug.add_paragraph()
        p.text = f"• {s_t}:\n  {s_d}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = SLATE
        p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 4: ARCHITECTURE 1 — BASELINE CNN
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4, LIGHT_BG)
    add_slide_header(s4, "Model Architecture 1: Custom Baseline CNN (Sequential)")

    # Left: Block Diagram Card
    add_card(s4, Inches(0.8), Inches(1.5), Inches(6.0), Inches(5.3))
    tb_b1 = s4.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.6), Inches(4.9))
    tf_b1 = tb_b1.text_frame
    tf_b1.word_wrap = True
    p = tf_b1.paragraphs[0]
    p.text = "Layer Topology & Tensor Dimensionality"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    layers = [
        ("Input Tensor", "64 × 64 × 3 RGB satellite image"),
        ("Conv Block 1", "32 filters (3×3), BatchNorm, ReLU, MaxPool (2×2) → (32, 32, 32)"),
        ("Conv Block 2", "64 filters (3×3), BatchNorm, ReLU, MaxPool (2×2) → (16, 16, 64)"),
        ("Conv Block 3", "128 filters (3×3), BatchNorm, ReLU, MaxPool (2×2) → (8, 8, 128)"),
        ("Global Avg Pool", "Collapses spatial 8×8 to a compact 128-dim vector (eliminates 8,000+ dense parameters)"),
        ("Fully Connected", "Dense (128 units, ReLU activation)"),
        ("Regularization", "Dropout (rate = 0.30) to prevent neuron co-adaptation"),
        ("Output Softmax", "Dense (10 units, Softmax activation) → Continuous probabilities")
    ]
    for l_t, l_d in layers:
        p = tf_b1.add_paragraph()
        p.text = f"• {l_t}: {l_d}"
        p.font.size = Pt(9)
        p.font.color.rgb = SLATE
        p.space_before = Pt(4)

    # Right: Technical Analysis Card
    add_card(s4, Inches(7.1), Inches(1.5), Inches(5.4), Inches(5.3))
    tb_b2 = s4.shapes.add_textbox(Inches(7.3), Inches(1.7), Inches(5.0), Inches(4.9))
    tf_b2 = tb_b2.text_frame
    tf_b2.word_wrap = True
    p = tf_b2.paragraphs[0]
    p.text = "Parameter Audit & Soft Computing Role"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    p = tf_b2.add_paragraph()
    p.text = "• Parameter Distribution:\n  - Total Parameters: 111,946\n  - Trainable Parameters: 111,498\n  - Non-Trainable Parameters: 448 (Batch Normalization running mean and variance updated via moving averages)"
    p.font.size = Pt(9.5)
    p.font.color.rgb = SLATE
    p.space_before = Pt(8)

    p = tf_b2.add_paragraph()
    p.text = "• Role of Batch Normalization:\n  Normalizes activations across mini-batches to zero mean and unit variance. Dramatically mitigates Internal Covariate Shift, allowing faster backpropagation convergence."
    p.font.size = Pt(9.5)
    p.font.color.rgb = SLATE
    p.space_before = Pt(8)

    p = tf_b2.add_paragraph()
    p.text = "• Why Global Average Pooling?\n  Replaces classical Flattening. Prevents spatial overfitting and drastically limits weight count, making the model fast enough for edge satellite deployment."
    p.font.size = Pt(9.5)
    p.font.color.rgb = SLATE
    p.space_before = Pt(8)

    # =========================================================================
    # SLIDE 5: ARCHITECTURE 2 — RESNET-18 (FROM SCRATCH)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5, LIGHT_BG)
    add_slide_header(s5, "Model Architecture 2: ResNet-18 Engineered from Scratch")

    # Left: Residual Learning Math Card
    add_card(s5, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb_r1 = s5.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf_r1 = tb_r1.text_frame
    tf_r1.word_wrap = True
    p = tf_r1.paragraphs[0]
    p.text = "The Residual Learning Formulation"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    p = tf_r1.add_paragraph()
    p.text = "• The Degradation Problem:\n  As neural depth increases, plain networks suffer optimization saturation where training accuracy degrades (not overfitting)."
    p.font.size = Pt(9.5)
    p.font.color.rgb = SLATE
    p.space_before = Pt(6)

    p = tf_r1.add_paragraph()
    p.text = "• Mathematical Skip Connection:\n  H(x) = F(x) + x"
    p.font.name = "Consolas"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE
    p.space_before = Pt(6)

    p = tf_r1.add_paragraph()
    p.text = "• Unimpeded Gradient Highway:\n  During backpropagation:\n  ∂L/∂x = (∂L/∂H) · (∂F/∂x + 1)\n  Even if intermediate layer gradients ∂F/∂x vanish, the +1 term preserves clean error propagation directly back to the earliest layers!"
    p.font.size = Pt(9.5)
    p.font.color.rgb = SLATE
    p.space_before = Pt(6)

    p = tf_r1.add_paragraph()
    p.text = "• Identity vs. 1×1 Projection:\n  When stride=2 downsamples spatial dimensions (e.g., 16×16 → 8×8), a 1×1 convolution with BatchNorm matches tensor shapes for addition."
    p.font.size = Pt(9.5)
    p.font.color.rgb = SLATE
    p.space_before = Pt(6)

    # Right: Stages Breakdown Card
    add_card(s5, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb_r2 = s5.shapes.add_textbox(Inches(7.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf_r2 = tb_r2.text_frame
    tf_r2.word_wrap = True
    p = tf_r2.paragraphs[0]
    p.text = "4-Stage Residual Hierarchy (11.19M Params)"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    r_stages = [
        ("Stem Stage", "7×7 Conv (stride 2, 64 filters) → BN → ReLU → 3×3 MaxPool (stride 2). Output: 16×16×64"),
        ("Stage 1 (16×16)", "2 BasicBlocks (64 filters, stride 1). Identity shortcuts."),
        ("Stage 2 (8×8)", "2 BasicBlocks (128 filters, stride 2). 1×1 Projection shortcut on Block 1."),
        ("Stage 3 (4×4)", "2 BasicBlocks (256 filters, stride 2). 1×1 Projection shortcut on Block 1."),
        ("Stage 4 (2×2)", "2 BasicBlocks (512 filters, stride 2). 1×1 Projection shortcut on Block 1."),
        ("Classifier Head", "GlobalAveragePooling2D (512-dim) → Dense(10, Softmax)")
    ]
    for st_t, st_d in r_stages:
        p = tf_r2.add_paragraph()
        p.text = f"• {st_t}:\n  {st_d}"
        p.font.size = Pt(9)
        p.font.color.rgb = SLATE
        p.space_before = Pt(4)

    p = tf_r2.add_paragraph()
    p.text = "CRUCIAL NOTE: Trained 100% from scratch. No ImageNet weights were used, providing an untainted architectural comparison!"
    p.font.size = Pt(9)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 6: TRAINING DYNAMICS & BACKPROPAGATION CONVERGENCE
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6, LIGHT_BG)
    add_slide_header(s6, "Training Protocol, Optimization & Backpropagation Dynamics")

    # Card 1: Hyperparameters
    add_card(s6, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb_h = s6.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf_h = tb_h.text_frame
    tf_h.word_wrap = True
    p = tf_h.paragraphs[0]
    p.text = "Backpropagation Hyperparameters"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    hparams = [
        ("Loss Function", "Sparse Categorical Cross-Entropy. Operates on integer targets {0..9} directly, eliminating memory-heavy one-hot encoding."),
        ("Optimizer", "Adam (Adaptive Moment Estimation). Combines Momentum (first moment β₁=0.9) and RMSprop (second moment β₂=0.999)."),
        ("Initial Learning Rate", "η = 0.001 (1e-3). Optimal initial step-size for gradient descent."),
        ("Batch Size", "32 samples per step (~591 backpropagation iterations per epoch across 18,900 training images)."),
        ("Epochs Budget", "20 epochs maximum under fixed SEED=42.")
    ]
    for hp_t, hp_d in hparams:
        p = tf_h.add_paragraph()
        p.text = f"• {hp_t}:\n  {hp_d}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = SLATE
        p.space_before = Pt(6)

    # Card 2: Adaptive Callbacks
    add_card(s6, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb_cb = s6.shapes.add_textbox(Inches(7.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf_cb = tb_cb.text_frame
    tf_cb.word_wrap = True
    p = tf_cb.paragraphs[0]
    p.text = "Adaptive Learning & Checkpointing Callbacks"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    cbs = [
        ("ReduceLROnPlateau", "Monitors validation loss. When progress stalls (patience=3), factor=0.2 drops learning rate (0.001 → 0.0002 → 0.00004). Allows fine-grained settling into narrow loss minima."),
        ("ModelCheckpoint", "Monitors val_loss with save_best_only=True. Guarantees that only the model weights yielding optimal generalizability are serialized to disk."),
        ("EarlyStopping", "Patience=5 restores best weights if validation loss fails to achieve a new minimum, effectively eliminating late-epoch overfitting."),
        ("Smooth Convergence Observed", "Both training and validation loss curves decreased in lockstep with negligible train-val gap (1.2% in CNN, 1.7% in ResNet-18).")
    ]
    for cb_t, cb_d in cbs:
        p = tf_cb.add_paragraph()
        p.text = f"• {cb_t}:\n  {cb_d}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = SLATE
        p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 7: EMPIRICAL BENCHMARK RESULTS
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7, LIGHT_BG)
    add_slide_header(s7, "Empirical Evaluation on Independent Test Set (2,700 Samples)")

    # Big Comparative Table Card
    add_card(s7, Inches(0.8), Inches(1.5), Inches(11.733), Inches(2.5))
    tb_tbl = s7.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.333), Inches(2.2))
    tf_tbl = tb_tbl.text_frame
    p = tf_tbl.paragraphs[0]
    p.text = "Official Test Benchmark Results (results/final_test_results.csv)"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = NAVY

    rows = [
        "METRIC                   | BASELINE CNN (SCRATCH) | RESNET-18 (SCRATCH) | DELTA / SIGNIFICANCE",
        "-------------------------+------------------------+---------------------+---------------------------------",
        "Test Accuracy            | 91.11%                 | 94.04%              | +2.93 percentage points gain",
        "Test Loss (Cross-Entropy)| 0.2627                 | 0.1737              | -33.9% reduction in loss",
        "Macro Precision          | 91.53%                 | 93.89%              | Superior false positive control",
        "Macro Recall             | 90.86%                 | 94.00%              | Superior true positive capture",
        "Macro F1-Score           | 90.92%                 | 93.92%              | +3.00% harmonic mean improvement",
        "Total Misclassifications | 240 / 2,700 errors     | 161 / 2,700 errors  | 32.9% ERROR REDUCTION (79 fewer)"
    ]
    for r in rows:
        p = tf_tbl.add_paragraph()
        p.text = r
        p.font.name = "Consolas"
        p.font.size = Pt(8.5)
        p.font.color.rgb = DARK_BLUE if "32.9%" in r or "94.04%" in r else SLATE
        p.space_before = Pt(1)

    # Bottom Analysis Cards (Left: Why ResNet won, Right: Class difficulty)
    add_card(s7, Inches(0.8), Inches(4.2), Inches(5.7), Inches(2.6))
    tb_w1 = s7.shapes.add_textbox(Inches(1.0), Inches(4.3), Inches(5.3), Inches(2.4))
    tf_w1 = tb_w1.text_frame
    tf_w1.word_wrap = True
    p = tf_w1.paragraphs[0]
    p.text = "Why ResNet-18 Outperformed Baseline CNN"
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p = tf_w1.add_paragraph()
    p.text = "• Error Cut by ~1/3: Cut misclassifications from 240 to 161.\n• Multi-Scale Receptive Fields: 4 residual stages allow extracting fine edges in Stage 1 and macro-structures in Stage 4.\n• Better Probability Calibration: 0.1737 test loss confirms ResNet-18 outputs much sharper, more confident Softmax distributions."
    p.font.size = Pt(9)
    p.font.color.rgb = SLATE
    p.space_before = Pt(4)

    add_card(s7, Inches(6.8), Inches(4.2), Inches(5.7), Inches(2.6))
    tb_w2 = s7.shapes.add_textbox(Inches(7.0), Inches(4.3), Inches(5.3), Inches(2.4))
    tf_w2 = tb_w2.text_frame
    tf_w2.word_wrap = True
    p = tf_w2.paragraphs[0]
    p.text = "Confusion Matrix Physical Phenomena"
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p = tf_w2.add_paragraph()
    p.text = "• Highest Class — SeaLake (98.33% F1): Water completely absorbs Near-Infrared and Red light, creating an unambiguous spectral signature.\n• Hardest Class — PermanentCrop (89.20% Recall): Orchards and vineyards feature exposed soil and wild grasses between tree rows, mimicking HerbaceousVegetation at 10m GSD."
    p.font.size = Pt(9)
    p.font.color.rgb = SLATE
    p.space_before = Pt(4)

    # =========================================================================
    # SLIDE 8: SYSTEM DEPLOYMENT & LIVE PLATFORM
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8, LIGHT_BG)
    add_slide_header(s8, "System Architecture: FastAPI Backend & React 18 Research Dashboard")

    # Left: Architecture Flow
    add_card(s8, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb_d1 = s8.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf_d1 = tb_d1.text_frame
    tf_d1.word_wrap = True
    p = tf_d1.paragraphs[0]
    p.text = "Decoupled Full-Stack Architecture"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    p = tf_d1.add_paragraph()
    p.text = "1. Pre-Warmed Server Initialization:\n   FastAPI lifespan event preloads both Keras models (134 MB) into RAM at startup, avoiding 2-second disk loads per call."
    p.font.size = Pt(9.5)
    p.font.color.rgb = SLATE
    p.space_before = Pt(6)

    p = tf_d1.add_paragraph()
    p.text = "2. REST Inference Endpoint (/api/predict):\n   Receives multipart image or tile ID → PIL RGB decode → 64×64 resize → Z-score standardization → Forward pass → Softmax ranking."
    p.font.size = Pt(9.5)
    p.font.color.rgb = SLATE
    p.space_before = Pt(6)

    p = tf_d1.add_paragraph()
    p.text = "3. Ultra-Low Inference Latency:\n   Delivers live predictions in < 35 milliseconds per image patch, demonstrating production viability."
    p.font.size = Pt(9.5)
    p.font.color.rgb = GREEN
    p.space_before = Pt(6)

    # Right: React Dashboard features
    add_card(s8, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb_d2 = s8.shapes.add_textbox(Inches(7.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf_d2 = tb_d2.text_frame
    tf_d2.word_wrap = True
    p = tf_d2.paragraphs[0]
    p.text = "Interactive Academic UI Features"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    dash_features = [
        ("1. Overview Dashboard", "High-level research summary, project objectives, KPI cards, and comparative metric tables."),
        ("2. Dataset Explorer", "Dynamic distribution charts and interactive tile browser across all 10 EuroSAT categories."),
        ("3. Model Architectures", "Interactive layer-by-layer sequence flowcharts with complete parameter breakdowns."),
        ("4. Performance Analytics", "Recharts training curves (Accuracy/Loss toggles) and 10×10 confusion matrix heatmaps."),
        ("5. Live Classification", "Drag-and-drop custom upload, 1-click preset testing, model toggle (ResNet-18 vs CNN), and full 10-class probability distribution bars.")
    ]
    for df_t, df_d in dash_features:
        p = tf_d2.add_paragraph()
        p.text = f"• {df_t}:\n  {df_d}"
        p.font.size = Pt(9)
        p.font.color.rgb = SLATE
        p.space_before = Pt(4)

    # =========================================================================
    # SLIDE 9: CONCLUSION & FUTURE WORK
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9, LIGHT_BG)
    add_slide_header(s9, "Project Conclusion & Major Project Roadmap")

    # Card 1: Key Conclusions
    add_card(s9, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb_c1 = s9.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True
    p = tf_c1.paragraphs[0]
    p.text = "Key Research Conclusions"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    conclusions = [
        ("Residual Learning Advantage", "Proved that residual skip connections provide tangible accuracy gains (+2.93 pp) on 64×64 satellite scenes without needing natural-image transfer learning."),
        ("Significant Error Mitigation", "ResNet-18 reduced test misclassifications by 32.9% (79 fewer errors) and cut cross-entropy loss by 33.9%."),
        ("Soft Computing Validation", "Demonstrated that neural networks trained via backpropagation gracefully resolve spectral imprecision and atmospheric variation in Earth observation data."),
        ("Full-Stack Operationalization", "Bridged theoretical research and real-world utility by deploying a responsive (<35 ms) web platform.")
    ]
    for c_t, c_d in conclusions:
        p = tf_c1.add_paragraph()
        p.text = f"• {c_t}:\n  {c_d}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = SLATE
        p.space_before = Pt(6)

    # Card 2: Future Scope (Major Project)
    add_card(s9, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb_c2 = s9.shapes.add_textbox(Inches(7.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True
    p = tf_c2.paragraphs[0]
    p.text = "Proposed Future Work (Major Project Roadmap)"
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    futures = [
        ("Full 13-Band Multispectral Fusion", "Ingesting EuroSATallBands (NIR Band 8, SWIR Bands 11/12, Red Edge Bands 5-7) to resolve subtle spectral confusions in PermanentCrop and HerbaceousVegetation."),
        ("Dense Semantic Segmentation", "Moving from discrete patch classification to pixel-wise land cover mapping across continental swathes using U-Net and SegFormer."),
        ("Vision Transformers (ViT)", "Benchmarking self-attention transformer backbones against residual CNNs for long-range spatial dependency modeling."),
        ("Explainable AI (XAI) & Grad-CAM", "Generating class activation heatmaps to visually verify what ground features drive neural classification decisions.")
    ]
    for f_t, f_d in futures:
        p = tf_c2.add_paragraph()
        p.text = f"• {f_t}:\n  {f_d}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = SLATE
        p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 10: THANK YOU & Q&A
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10, LIGHT_BG)
    
    card_ty = add_card(s10, Inches(2.0), Inches(1.5), Inches(9.333), Inches(4.5), bg_color=WHITE, border_color=BLUE)
    tb_ty = s10.shapes.add_textbox(Inches(2.2), Inches(2.0), Inches(8.933), Inches(3.5))
    tf_ty = tb_ty.text_frame
    tf_ty.word_wrap = True
    
    p = tf_ty.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = "THANK YOU!"
    p.font.name = "Calibri"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = NAVY

    p = tf_ty.add_paragraph()
    p.alignment = PP_ALIGN.CENTER
    p.text = "DeepSatVision: AI-Based Land Use Classification from Sentinel-2 Images"
    p.font.name = "Calibri"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_before = Pt(12)

    p = tf_ty.add_paragraph()
    p.alignment = PP_ALIGN.CENTER
    p.text = "We are now ready for Questions and Discussion with the External Examiner."
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.color.rgb = SLATE
    p.space_before = Pt(10)

    p = tf_ty.add_paragraph()
    p.alignment = PP_ALIGN.CENTER
    p.text = "Live Demonstration Platform: http://127.0.0.1:8000"
    p.font.name = "Consolas"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE
    p.space_before = Pt(14)

    prs.save(out_path)
    print(f"[+] Successfully generated PowerPoint presentation: {out_path}")

if __name__ == "__main__":
    out_file = r"c:\PROJECTS\DeepSatVision\DeepSatVision_Viva_Presentation.pptx"
    create_presentation(out_file)

