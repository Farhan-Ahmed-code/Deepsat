import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=120, bottom=120, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def style_table(table, col_widths, header_bg="1E3A8A", alt_bg="F8FAFC"):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(table.rows):
        is_header = (i == 0)
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        for j, cell in enumerate(row.cells):
            cell.width = col_widths[j]
            set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
            if is_header:
                set_cell_background(cell, header_bg)
                for paragraph in cell.paragraphs:
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    for run in paragraph.runs:
                        run.font.bold = True
                        run.font.color.rgb = RGBColor(255, 255, 255)
                        run.font.size = Pt(9.5)
                        run.font.name = "Calibri"
            else:
                if i % 2 == 1:
                    set_cell_background(cell, "FFFFFF")
                else:
                    set_cell_background(cell, alt_bg)
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.font.size = Pt(9)
                        run.font.name = "Calibri"
                        run.font.color.rgb = RGBColor(30, 41, 59)

def add_callout(doc, text_list, title="EXAMINER KEY TAKEAWAY", border_hex="2563EB", bg_hex="EFF6FF"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, bg_hex)
    set_cell_margins(cell, top=160, bottom=160, left=200, right=180)
    
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/>'
        f'<w:left w:val="single" w:sz="36" w:space="0" w:color="{border_hex}"/>'
        f'<w:bottom w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(4)
    run_t = p.add_run(f"★ {title}: ")
    run_t.bold = True
    run_t.font.name = "Calibri"
    run_t.font.size = Pt(9.5)
    run_t.font.color.rgb = RGBColor(30, 58, 138)
    
    for idx, item in enumerate(text_list):
        if idx > 0:
            p = cell.add_paragraph()
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
        run_body = p.add_run(item)
        run_body.font.name = "Calibri"
        run_body.font.size = Pt(9)
        run_body.font.color.rgb = RGBColor(30, 41, 59)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def build_viva_document(output_path):
    doc = Document()
    
    # Page setup
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)
        
    # Document Title Block
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_after = Pt(2)
    r_inst = p_inst.add_run("AMITY UNIVERSITY UTTAR PRADESH, NOIDA\nAMITY SCHOOL OF ENGINEERING AND TECHNOLOGY")
    r_inst.font.name = "Calibri"
    r_inst.font.size = Pt(11)
    r_inst.font.bold = True
    r_inst.font.color.rgb = RGBColor(71, 85, 105)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(10)
    r_sub = p_sub.add_run("DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING\nB.Tech CSE (Data Science) — Semester VII | Minor Project (ETMN100)")
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(9.5)
    r_sub.font.color.rgb = RGBColor(100, 116, 139)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(6)
    r_title = p_title.add_run("DeepSatVision: AI-Based Land Use Classification from Sentinel-2 Images")
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(20)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(30, 58, 138)

    p_tag = doc.add_paragraph()
    p_tag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tag.paragraph_format.space_after = Pt(18)
    r_tag = p_tag.add_run("OFFICIAL EXTERNAL VIVA VOCE EXAMINATION MASTER DOSSIER")
    r_tag.font.name = "Calibri"
    r_tag.font.size = Pt(11)
    r_tag.font.bold = True
    r_tag.font.color.rgb = RGBColor(225, 29, 72)

    # Candidate & Guide Details Table
    meta_table = doc.add_table(rows=2, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_w = [Inches(3.25), Inches(3.25)]
    style_table(meta_table, col_w, header_bg="1E293B")
    
    meta_table.rows[0].cells[0].paragraphs[0].text = "STUDENT RESEARCHERS"
    meta_table.rows[0].cells[1].paragraphs[0].text = "FACULTY SUPERVISION"
    
    meta_table.rows[1].cells[0].paragraphs[0].text = (
        "• Farhan Ahmed Siddique (B.Tech CSE - DS, Sem VII)\n"
        "• Adesh Pal (B.Tech CSE - DS, Sem VII)\n"
        "Role: Architecture Engineering, Benchmarking & Deployment"
    )
    meta_table.rows[1].cells[1].paragraphs[0].text = (
        "• Dr Aakanshi Gupta\n"
        "Assistant Professor-III\n"
        "Department of Computer Science & Engineering, ASET"
    )
    
    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    def add_h1(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(16)
        h.paragraph_format.space_after = Pt(6)
        r = h.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(14)
        r.font.bold = True
        r.font.color.rgb = RGBColor(30, 58, 138)
        return h

    def add_h2(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(10)
        h.paragraph_format.space_after = Pt(4)
        r = h.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(15, 23, 42)
        return h

    def add_p(text, bold_prefix="", italic=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            rb = p.add_run(bold_prefix)
            rb.font.name = "Calibri"
            rb.font.size = Pt(10)
            rb.font.bold = True
            rb.font.color.rgb = RGBColor(30, 41, 59)
        r = p.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.font.italic = italic
        r.font.color.rgb = RGBColor(51, 65, 85)
        return p

    def add_bullet(bold_term, text):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        rb = p.add_run(bold_term + ": ")
        rb.font.name = "Calibri"
        rb.font.size = Pt(9.5)
        rb.font.bold = True
        rb.font.color.rgb = RGBColor(15, 23, 42)
        r = p.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(51, 65, 85)
        return p

    # =========================================================================
    # PART 1: COMPLETE PROJECT AUDIT & ARCHITECTURAL REALITY CHECK
    # =========================================================================
    add_h1("PART 1: PROJECT REPOSITORY AUDIT & ARCHITECTURAL REALITY CHECK")
    add_p(
        "A rigorous, objective analysis of the actual codebase, model checkpoints, dataset manifests, and evaluation files "
        "present in the project repository c:\\PROJECTS\\DeepSatVision confirms the following operational status:"
    )

    add_bullet("Actually Implemented Data Pipeline", 
               "data_loader.py dynamically constructs high-throughput tf.data pipelines ingesting 27,000 EuroSAT images "
               "via train.csv (18,900 samples), validation.csv (5,400 samples), and test.csv (2,700 samples).")
    add_bullet("Custom Baseline CNN Checkpoint", 
               "baseline_cnn.py implements a 3-block sequential CNN with 111,946 total parameters (111,498 trainable, 448 non-trainable). "
               "Weights are saved at models/best_baseline_cnn.keras (1.41 MB).")
    add_bullet("ResNet-18 (From Scratch) Checkpoint", 
               "resnet18.py implements the complete 18-layer residual architecture using Keras Functional API with 11,191,242 total parameters "
               "(11,181,642 trainable, 9,600 non-trainable). Weights are saved at models/best_resnet18.keras (134.5 MB).")
    add_bullet("Verified Test Results", 
               "results/final_test_results.csv confirms: Baseline CNN achieved 91.11% Test Accuracy (Loss: 0.2627, Misclassifications: 240/2,700). "
               "ResNet-18 achieved 94.04% Test Accuracy (Loss: 0.1737, Misclassifications: 161/2,700), giving a 32.9% reduction in classification errors.")
    add_bullet("Interactive Full-Stack Platform", 
               "FastAPI backend (backend/server.py) preloads both Keras models at startup and serves real-time inferences at /api/predict. "
               "A clean React 18 + Vite frontend provides an interactive demonstration platform for external university evaluation.")

    add_callout(doc, [
        "Pretrained Weights: Neither model uses ImageNet weights. Both were initialized randomly and trained from scratch.",
        "Spectral Bands: Only RGB bands were processed. EuroSATallBands (13 bands) remains available for Major Project work.",
        "Spatial Task: The project performs scene patch classification (64x64), not dense semantic segmentation (U-Net)."
    ], title="ACADEMIC HONESTY CHECK FOR VIVA VOCE")

    # =========================================================================
    # PART 2: FUNDAMENTALS & CONCEPTUAL TAXONOMY
    # =========================================================================
    add_h1("PART 2: FUNDAMENTALS FROM ABSOLUTE ZERO")
    add_p(
        "To satisfy the external examiner's fundamental inquiries, every core concept is structured with simple definitions, "
        "rigorous technical formulations, real-world context, and viva-ready speech prompts."
    )

    concepts = [
        ("Artificial Intelligence (AI)", 
         "Software simulating human cognitive intelligence.",
         "Systems that perceive environmental inputs, build mathematical representations, and optimize actions toward defined goals.",
         "Self-driving vehicles, voice assistants, automated satellite imagery auditing.",
         "AI is the overarching discipline under which DeepSatVision automates visual inspection of Earth surface changes.",
         "\"AI is the overarching field focused on building algorithms capable of visual perception and decision-making traditionally requiring human specialists.\""),
        
        ("Machine Learning (ML)",
         "Algorithms that learn patterns from training data rather than following static hand-written rules.",
         "Computational optimization methods where parameterized models infer functional mappings f(X) -> Y via empirical risk minimization.",
         "Spam detection filtering emails using vocabulary word frequencies.",
         "In traditional ML, humans hand-engineer textures; in Deep Learning, features are discovered directly from satellite pixels.",
         "\"Machine learning enables models to infer decision boundaries directly from data through gradient optimization rather than manual rule programming.\""),

        ("Deep Learning (DL)",
         "Multi-layered neural networks that extract hierarchical visual features automatically.",
         "Representation learning composing non-linear transformations across stacked layers to optimize high-dimensional parameter spaces.",
         "Face recognition across lighting variations; medical MRI lesion detection.",
         "Deep learning allows DeepSatVision to automatically learn edges in early layers and complex crop grids in deeper layers.",
         "\"Deep learning eliminates manual feature engineering by learning hierarchical spatial descriptors directly from raw image tensors.\""),

        ("Computer Vision (CV) & Image Classification",
         "Enabling computers to process, understand, and categorize digital images.",
         "Extracting spatial feature maps from tensor X in R^(H x W x C) and assigning a categorical class index y in {0, ..., K-1}.",
         "Automated quality inspection on factory conveyor belts.",
         "DeepSatVision maps a 64x64x3 satellite tile to one of 10 land cover classes.",
         "\"Image classification maps an input image tensor to a discrete categorical probability distribution over target classes.\""),

        ("Remote Sensing & Land Use / Land Cover (LULC)",
         "Observing the Earth from satellites without physical contact, differentiating natural land cover from human land use.",
         "Acquiring physical radiation signatures across electromagnetic bands to categorize biological land cover and socioeconomic land use.",
         "Tracking deforestation in the Amazon basin; municipal urban sprawl monitoring.",
         "DeepSatVision solves automated LULC classification using European Space Agency Sentinel-2 satellite data.",
         "\"Remote sensing captures surface reflectance from space, while LULC distinguishes physical land materials from socioeconomic human utilization.\""),

        ("Why Deep Learning & CNN vs ResNet-18?",
         "Deep neural architectures outperform classical algorithms by learning rich spatial hierarchies.",
         "Classical ML on satellite imagery relies on fragile hand-crafted indices. CNNs provide local translational invariance, "
         "while ResNet-18 introduces residual skip connections that prevent gradient decay in deep networks.",
         "Comparing a lightweight baseline against a deep residual model to evaluate whether residual connections yield real gains on low-resolution patches.",
         "DeepSatVision benchmarks a 111.9K parameter Baseline CNN against an 11.19M parameter ResNet-18, proving a 2.93% accuracy gain and 32.9% error reduction.",
         "\"We compared a custom Baseline CNN with ResNet-18 to evaluate whether deep residual skip connections justify their parameter footprint on 64x64 satellite tiles.\"")
    ]

    for title, s_def, t_def, rw_ex, rel, viva_spk in concepts:
        add_h2(title)
        add_bullet("Simple Definition", s_def)
        add_bullet("Technical Definition", t_def)
        add_bullet("Real-World Example", rw_ex)
        add_bullet("Relation to DeepSatVision", rel)
        add_bullet("Examiner Spoken Answer", viva_spk)

    # =========================================================================
    # PART 3: THE EUROSAT DATASET DEEP DIVE
    # =========================================================================
    add_h1("PART 3: UNDERSTANDING THE EUROSAT DATASET COMPLETELY")
    add_p(
        "EuroSAT is a georeferenced benchmark dataset created by Patrick Helber et al. (German Research Center for Artificial "
        "Intelligence, DFKI, 2019) containing 27,000 Copernicus Sentinel-2 satellite image patches across 10 distinct classes."
    )

    add_bullet("Total Imagery", "27,000 georeferenced satellite scenes.")
    add_bullet("Spatial Resolution", "10 meters Ground Sampling Distance (GSD) per pixel. A 64x64 patch covers 640m x 640m (0.4096 sq km).")
    add_bullet("Tensor Dimensions", "64 x 64 x 3 (Height, Width, RGB Channels). 24-bit JPEG format.")
    add_bullet("Splitting Ratio", "70% Training (18,900 images), 20% Validation (5,400 images), 10% Testing (2,700 images). Seed = 42.")

    add_h2("Detailed Breakdown of the 10 EuroSAT Classes")
    
    class_table = doc.add_table(rows=11, cols=4)
    c_widths = [Inches(1.2), Inches(1.8), Inches(1.8), Inches(1.7)]
    style_table(class_table, c_widths)
    
    headers = ["Class Name", "Visual Appearance", "Real-World Application", "Classification Difficulty"]
    for j, h in enumerate(headers):
        class_table.rows[0].cells[j].paragraphs[0].text = h
        
    class_data = [
        ("AnnualCrop", "Plowed soil lines, seasonal crops, bare earth patches", "Crop yield prediction & subsidy monitoring", "Confused with PermanentCrop & HerbaceousVegetation"),
        ("Forest", "Dense canopy clusters, rough texture, low red reflectance", "Carbon stock accounting & deforestation alerts", "Confused with dense orchards (PermanentCrop)"),
        ("HerbaceousVeg", "Natural wild meadows, grasslands, scrubland", "Wildfire risk assessment & biodiversity tracking", "Spectral overlap with Pastures and fallow cropland"),
        ("Highway", "Linear asphalt/concrete ribbons slicing through terrain", "Infrastructure planning & transit network updates", "Narrow roads cross-cutting residential or forest areas"),
        ("Industrial", "Large rectilinear warehouses, asphalt yards, flat roofs", "Urban commercial zoning & economic tracking", "Visual similarity to dense clustered residential roofs"),
        ("Pasture", "Smooth, enclosed green grazing fields, uniform texture", "Livestock management & sustainable pasture audits", "Structurally near-identical to wild HerbaceousVegetation"),
        ("PermanentCrop", "Vineyards, orchards with structured geometric grids", "High-value cash crop yield forecasting", "Lowest recall (89.2%) due to exposed soil between rows"),
        ("Residential", "High spatial frequency: small roofs, secondary streets", "Population distribution & urban density mapping", "Roof reflections overlap with small industrial units"),
        ("River", "Curvilinear, sinuous water bodies with sediment tint", "Watershed protection & flood risk management", "Narrow waterways confused with highways or shadows"),
        ("SeaLake", "Broad, flat, uniform low-reflectance water absorption", "Reservoir volume tracking & aquatic conservation", "Highest accuracy (98.33%); easy spectral separation")
    ]
    
    for row_idx, row in enumerate(class_data, start=1):
        for col_idx, text in enumerate(row):
            class_table.rows[row_idx].cells[col_idx].paragraphs[0].text = text

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    add_bullet("What a Pixel Represents", "In EuroSAT, one pixel corresponds to 10m x 10m of Earth surface. A 64x64 grid represents a 640m x 640m landscape.")
    add_bullet("What Channels Mean", "Three color bands: Red (Band 4, ~665nm), Green (Band 3, ~560nm), Blue (Band 2, ~490nm).")
    add_bullet("Why 70:20:10 Split", "70% (18,900) gives sufficient gradient diversity; 20% (5,400) ensures stable validation checkpoints; 10% (2,700) provides an independent test set.")
    add_bullet("Data Leakage Prevention", "Splits were strictly segregated prior to training. Normalization statistics were frozen globally. Augmentation was applied only to training data.")

    # =========================================================================
    # PART 4: DATA EXPLORATION AND PREPROCESSING
    # =========================================================================
    add_h1("PART 4: DATA PREPROCESSING & THE TF.DATA PIPELINE")
    add_p(
        "A deep neural network cannot achieve stable convergence when presented with raw, unnormalized integer images. "
        "The complete preprocessing flow implemented in data_loader.py is mathematically structured as follows:"
    )

    add_bullet("1. File Ingestion", "tf.io.read_file reads the JPEG file as a byte string from disk.")
    add_bullet("2. JPEG Decoding", "tf.image.decode_jpeg decodes the byte stream into a 3D uint8 tensor with values in [0, 255].")
    add_bullet("3. Geometric Resizing", "tf.image.resize ensures standard 64x64 dimensions.")
    add_bullet("4. Float Scaling", "tf.cast(img, tf.float32) / 255.0 scales integer values into the normalized range [0.0, 1.0].")
    add_bullet("5. Z-Score Normalization", "Applies channel-wise standardization: X_norm = (X - Mean) / StdDev.")

    add_p("EuroSAT Channel-Wise Dataset Statistics (from Exploratory Data Analysis):", bold_prefix="Dataset Statistics: ")
    add_p("Mean Vector:   [Red = 0.3484,  Green = 0.3824,  Blue = 0.4085]\n"
          "StdDev Vector: [Red = 0.2102,  Green = 0.1413,  Blue = 0.1186]", italic=True)

    add_h2("Numerical Normalization Walkthrough")
    add_p(
        "Assume a pixel in a satellite tile has raw RGB intensities of [R=180, G=95, B=50]:\n"
        "• Step 1: Scale to [0, 1]:\n"
        "  R = 180 / 255.0 = 0.7059 | G = 95 / 255.0 = 0.3725 | B = 50 / 255.0 = 0.1961\n"
        "• Step 2: Subtract Channel Means:\n"
        "  R: 0.7059 - 0.3484 = +0.3575\n"
        "  G: 0.3725 - 0.3824 = -0.0099\n"
        "  B: 0.1961 - 0.4085 = -0.2124\n"
        "• Step 3: Divide by Channel Standard Deviations:\n"
        "  Normalized R = +0.3575 / 0.2102 = +1.7008\n"
        "  Normalized G = -0.0099 / 0.1413 = -0.0701\n"
        "  Normalized B = -0.2124 / 0.1186 = -1.7909\n"
        "Outcome: The network receives zero-centered inputs with unit variance, preventing gradient explosion."
    )

    add_h2("Data Augmentation & High-Performance tf.data Optimization")
    add_bullet("Horizontal & Vertical Flips", "Randomly mirrored (p=0.5). Valid because satellite sensors view Earth from an orthogonal nadir perspective.")
    add_bullet("Random Rotation (+/-18 deg)", "factor=0.05 rotates tiles randomly. Terrestrial features have no canonical orientation.")
    add_bullet("Training-Only Constraint", "Augmentation runs only on the training split. Validation and test splits remain unaugmented.")
    add_bullet("tf.data Shuffling", "dataset.shuffle(buffer_size=N, seed=42) breaks temporal and class-ordering correlations across batches.")
    add_bullet("tf.data Parallel Mapping", "num_parallel_calls=tf.data.AUTOTUNE utilizes all available CPU cores for concurrent decoding.")
    add_bullet("tf.data Prefetching", "dataset.prefetch(buffer_size=tf.data.AUTOTUNE) overlaps CPU preprocessing of batch N+1 with GPU execution on batch N.")

    # =========================================================================
    # PART 5: CNN — COMPLETE TECHNICAL EXPLANATION
    # =========================================================================
    add_h1("PART 5: CUSTOM BASELINE CNN ARCHITECTURE")
    add_p(
        "A Convolutional Neural Network preserves spatial relationships through local receptive fields, shared weights, "
        "and pooling operations. The custom Baseline CNN (baseline_cnn.py) uses three sequential feature extraction blocks."
    )

    cnn_table = doc.add_table(rows=16, cols=5)
    cnn_widths = [Inches(1.2), Inches(1.3), Inches(1.2), Inches(1.4), Inches(1.4)]
    style_table(cnn_table, cnn_widths)
    
    cnn_headers = ["Layer Name", "Operation", "Kernel / Stride", "Output Shape", "Parameters"]
    for j, h in enumerate(cnn_headers):
        cnn_table.rows[0].cells[j].paragraphs[0].text = h
        
    cnn_data = [
        ("Input", "InputLayer", "-", "(64, 64, 3)", "0"),
        ("conv_block1_conv", "Conv2D (Same)", "32 filters, 3x3, s=1", "(64, 64, 32)", "896"),
        ("conv_block1_bn", "BatchNormalization", "gamma, beta, mu, var", "(64, 64, 32)", "128 (64 non-train)"),
        ("conv_block1_relu", "ReLU Activation", "max(0, x)", "(64, 64, 32)", "0"),
        ("conv_block1_pool", "MaxPooling2D", "2x2 pool, stride 2", "(32, 32, 32)", "0"),
        ("conv_block2_conv", "Conv2D (Same)", "64 filters, 3x3, s=1", "(32, 32, 64)", "18,496"),
        ("conv_block2_bn", "BatchNormalization", "gamma, beta, mu, var", "(32, 32, 64)", "256 (128 non-train)"),
        ("conv_block2_relu", "ReLU Activation", "max(0, x)", "(32, 32, 64)", "0"),
        ("conv_block2_pool", "MaxPooling2D", "2x2 pool, stride 2", "(16, 16, 64)", "0"),
        ("conv_block3_conv", "Conv2D (Same)", "128 filters, 3x3, s=1", "(16, 16, 128)", "73,856"),
        ("conv_block3_bn", "BatchNormalization", "gamma, beta, mu, var", "(16, 16, 128)", "512 (256 non-train)"),
        ("conv_block3_relu", "ReLU Activation", "max(0, x)", "(16, 16, 128)", "0"),
        ("conv_block3_pool", "MaxPooling2D", "2x2 pool, stride 2", "(8, 8, 128)", "0"),
        ("global_avg_pool", "GlobalAvgPool2D", "Average over 8x8", "(128,)", "0"),
        ("fc_dense", "Dense + ReLU", "128 units", "(128,)", "16,512"),
    ]
    for row_idx, row in enumerate(cnn_data, start=1):
        for col_idx, text in enumerate(row):
            cnn_table.rows[row_idx].cells[col_idx].paragraphs[0].text = text

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    add_p(
        "Final Layers: Dropout(rate=0.30, 0 params) -> Output Dense(10 units, activation='softmax', 1,290 params).\n"
        "Total Parameters: 111,946 | Trainable: 111,498 | Non-Trainable (Batch Normalization): 448."
    )

    add_bullet("Why Filters Increase (32 -> 64 -> 128)", 
               "Early layers capture simple edges and textures; deeper layers combine these into complex class patterns like field boundaries and building layouts.")
    add_bullet("Why Global Average Pooling", 
               "Collapses each 8x8 feature map into a single average value. Replaces a Flatten layer, reducing parameters from 8,192 to 128 and preventing overfitting.")
    add_bullet("Why Dropout is 0.30", 
               "During training, 30% of dense activations are randomly dropped per batch, preventing co-adaptation of neurons.")
    add_bullet("Softmax Mathematical Operation", 
               "P(y=c | x) = exp(z_c) / sum_j exp(z_j). Exponentiates raw logits and normalizes them into a probability distribution summing to 1.0.")

    # =========================================================================
    # PART 6: RESNET-18 — COMPLETE TECHNICAL EXPLANATION
    # =========================================================================
    add_h1("PART 6: RESNET-18 ARCHITECTURE (FROM SCRATCH)")
    add_p(
        "ResNet-18 was introduced by Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun (Microsoft Research, 2015) in "
        "their landmark paper 'Deep Residual Learning for Image Recognition'. It fundamentally resolved the degradation problem in deep networks."
    )

    add_bullet("The Degradation Problem", 
               "As plain networks grow deeper, training accuracy degrades because deep unreferenced parameterizations struggle to learn simple identity mappings.")
    add_bullet("The Residual Formulation", 
               "Rather than learning H(x), stacked layers learn the residual mapping F(x) = H(x) - x, giving the final output: H(x) = F(x) + x.")
    add_bullet("Gradient Flow Highway", 
               "During backpropagation: dL/dx = (dL/dH) * (dF/dx + 1). The +1 term ensures gradients flow back to early layers even if dF/dx approaches zero.")
    add_bullet("Identity vs Projection Shortcuts", 
               "When dimensions match, x is added directly. When spatial size halves (stride=2) or channels double, a 1x1 conv with BatchNorm aligns dimensions.")

    add_h2("Complete ResNet-18 Architectural Hierarchy")
    add_bullet("Stem Stage", "Conv2D (64 filters, 7x7, stride=2, padding=same) -> BatchNorm -> ReLU -> MaxPooling2D (3x3, stride=2). Output: 16x16x64.")
    add_bullet("Stage 1 (64 filters)", "2 Basic Residual Blocks. Stride 1. Feature map remains 16x16x64. Pure identity shortcuts.")
    add_bullet("Stage 2 (128 filters)", "2 Basic Residual Blocks. Stride 2 downsampling on Block 1. Feature map becomes 8x8x128. Uses a 1x1 projection shortcut.")
    add_bullet("Stage 3 (256 filters)", "2 Basic Residual Blocks. Stride 2 downsampling on Block 1. Feature map becomes 4x4x256. Uses a 1x1 projection shortcut.")
    add_bullet("Stage 4 (512 filters)", "2 Basic Residual Blocks. Stride 2 downsampling on Block 1. Feature map becomes 2x2x512. Uses a 1x1 projection shortcut.")
    add_bullet("Classifier Head", "GlobalAveragePooling2D collapses 2x2x512 to a 512-dim vector -> Dense(10, activation='softmax').")

    add_p(
        "Parameter Audit: Total Parameters = 11,191,242 | Trainable = 11,181,642 | Non-Trainable (BatchNorm) = 9,600.\n"
        "Important: This model was built using the Keras Functional API and trained entirely from scratch without ImageNet weights."
    )

    # =========================================================================
    # PART 7: MODEL TRAINING REGIME & OPTIMIZATION
    # =========================================================================
    add_h1("PART 7: MODEL TRAINING REGIME & OPTIMIZATION")
    add_p(
        "Both models were trained under identical conditions to ensure a fair, controlled comparison:"
    )

    add_bullet("Optimizer", "Adam (Adaptive Moment Estimation) with beta1=0.9, beta2=0.999, epsilon=1e-7.")
    add_bullet("Initial Learning Rate", "lr = 0.001 (1e-3).")
    add_bullet("Loss Function", "Sparse Categorical Cross-Entropy (operates directly on integer class indices).")
    add_bullet("Batch Size", "32 samples per step (~591 optimization iterations per epoch on 18,900 samples).")
    add_bullet("Training Horizon", "20 epochs maximum with checkpointing on validation loss.")
    add_bullet("Reproducibility Seed", "SEED = 42 fixed across NumPy, TensorFlow, and Python random.")

    add_h2("Active Training Callbacks")
    add_bullet("ModelCheckpoint", "Monitors val_loss. Saves only the weights achieving the best validation loss (models/best_*.keras).")
    add_bullet("EarlyStopping", "Monitors val_loss with patience=5. Restores best weights if validation loss fails to improve for 5 epochs.")
    add_bullet("ReduceLROnPlateau", "Monitors val_loss with patience=3 and factor=0.2. Drops learning rate (0.001 -> 0.0002 -> 0.00004) when progress stalls.")

    add_h2("The Training Lifecycle per Mini-Batch")
    add_p(
        "1. Load Batch: 32 preprocessed image tensors (32, 64, 64, 3) and integer labels (32,).\n"
        "2. Forward Propagation: Tensors pass through convolutional layers, batch norms, and activations to yield output logits.\n"
        "3. Loss Computation: Sparse Categorical Cross-Entropy computes error: L = -log(P(y_true)).\n"
        "4. Backpropagation: Gradients dL/dW are calculated via reverse-mode automatic differentiation.\n"
        "5. Weight Update: Adam updates weights using running first (momentum) and second (RMSprop) moment estimates.\n"
        "6. Validation Check: At epoch end, the validation set is evaluated without dropout or augmentation to update callbacks."
    )

    # =========================================================================
    # PART 8: EVALUATION METRICS & EMPIRICAL AUDIT
    # =========================================================================
    add_h1("PART 8: EVALUATION METRICS & EMPIRICAL AUDIT")
    add_p(
        "Model performance was evaluated on the independent 2,700-image test set (results/final_test_results.csv):"
    )

    res_table = doc.add_table(rows=3, cols=6)
    r_widths = [Inches(1.5), Inches(1.0), Inches(1.0), Inches(1.0), Inches(1.0), Inches(1.0)]
    style_table(res_table, r_widths)
    
    r_headers = ["Model", "Accuracy", "Test Loss", "Precision", "Recall", "F1-Score"]
    for j, h in enumerate(r_headers):
        res_table.rows[0].cells[j].paragraphs[0].text = h
        
    res_data = [
        ("Baseline CNN", "91.11%", "0.2627", "91.53%", "90.86%", "90.92%"),
        ("ResNet-18 (Scratch)", "94.04%", "0.1737", "93.89%", "94.00%", "93.92%")
    ]
    for row_idx, row in enumerate(res_data, start=1):
        for col_idx, text in enumerate(row):
            res_table.rows[row_idx].cells[col_idx].paragraphs[0].text = text

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_h2("Key Findings for the External Examiner")
    add_bullet("Accuracy Gain", "ResNet-18 achieved 94.04% vs 91.11% (+2.93 percentage points higher).")
    add_bullet("Error Reduction", "Baseline CNN misclassified 240 / 2,700 images. ResNet-18 misclassified 161 / 2,700 images (79 fewer errors, a 32.9% reduction).")
    add_bullet("Loss Improvement", "Test loss dropped from 0.2627 to 0.1737, reflecting higher confidence and calibration in ResNet-18's predictions.")
    add_bullet("Macro Averaging", "Macro metrics calculate scores independently per class and average them equally, ensuring minority classes are evaluated fairly.")
    add_bullet("Most Accurate Class", "SeaLake achieved 98.33% accuracy due to distinct low-reflectance water absorption.")
    add_bullet("Hardest Class", "PermanentCrop achieved 89.2% recall due to visual confusion between orchard tree rows, herbaceous vegetation, and annual crops.")

    # =========================================================================
    # PART 9: PYTHON AND TENSORFLOW CODE REPOSITORY TOUR
    # =========================================================================
    add_h1("PART 9: PYTHON AND TENSORFLOW SOURCE CODE TOUR")
    add_p(
        "A file-by-file reference for answering codebase implementation questions:"
    )

    scripts = [
        ("data_loader.py", 
         "Builds the tf.data pipeline. Contains load_and_preprocess_image(), Z-score normalization constants "
         "(NORM_MEAN, NORM_STD), and get_dataset() with parallel mapping and prefetching."),
        ("baseline_cnn.py", 
         "Defines build_baseline_model() using tf.keras.Sequential, stacking 3 Conv2D/BatchNorm/ReLU/MaxPool blocks, "
         "GlobalAveragePooling2D, Dense(128), Dropout(0.3), and Dense(10, Softmax)."),
        ("resnet18.py", 
         "Implements residual_block() and build_resnet18_model() using the Keras Functional API, adding 1x1 convolution "
         "projection shortcuts when downsampling."),
        ("train_baseline.py", 
         "Compiles the CNN with Adam and SparseCategoricalCrossentropy, configures ModelCheckpoint, EarlyStopping, "
         "and ReduceLROnPlateau, trains for 20 epochs, and logs history to JSON."),
        ("train_resnet18.py", 
         "Trains ResNet-18 under identical hyperparameters and seeds, saving weights to models/best_resnet18.keras."),
        ("evaluate_models.py", 
         "Loads trained models, runs inference on test.csv, computes classification reports and confusion matrices, "
         "and exports results/final_test_results.csv."),
        ("backend/server.py", 
         "FastAPI server that preloads models at startup via lifespan context manager and serves prediction endpoints.")
    ]

    for fname, fdesc in scripts:
        add_bullet(fname, fdesc)

    # =========================================================================
    # PART 10: FASTAPI BACKEND AND REACT WEBSITE
    # =========================================================================
    add_h1("PART 10: FASTAPI BACKEND & REACT PLATFORM")
    add_p(
        "The project includes an interactive web platform demonstrating live model inference for external evaluation."
    )

    add_bullet("Frontend Stack", "React 18, Vite, TypeScript, Tailwind CSS, Recharts, Lucide React.")
    add_bullet("Backend Stack", "Python 3.11/3.12, FastAPI, Uvicorn ASGI, TensorFlow 2.18, Pillow, NumPy.")
    add_bullet("API Architecture", "FastAPI serves RESTful endpoints returning JSON responses with CORS enabled.")
    add_bullet("Single-Process Launcher", "run_app.py starts the Uvicorn server, mounts frontend/dist static files, and binds to http://127.0.0.1:8000.")

    add_h2("API Endpoints Reference")
    add_bullet("GET /api/health", "Returns backend status and confirmation of preloaded models.")
    add_bullet("GET /api/project-info", "Returns institutional metadata, student names, and faculty guide details.")
    add_bullet("GET /api/dataset-info", "Returns class distribution numbers and split statistics.")
    add_bullet("GET /api/models", "Returns parameter counts and layer details for both models.")
    add_bullet("GET /api/model-metrics", "Returns evaluation metrics, training curve points, and confusion matrices.")
    add_bullet("GET /api/sample-images", "Returns sample EuroSAT image URLs for 1-click test evaluation.")
    add_bullet("POST /api/predict", "Receives an image and model selection, runs inference, and returns the predicted class, confidence, and probabilities.")

    add_h2("Why Models Are Preloaded at Startup")
    add_p(
        "Loading a 134 MB Keras model from disk takes 1.5 to 3 seconds. Preloading both models into memory "
        "during FastAPI startup keeps the computation graph warm in RAM, reducing live inference latency to under 30–50 ms."
    )

    # =========================================================================
    # PART 11: 5–7 MINUTE LIVE DEMONSTRATION SCRIPT
    # =========================================================================
    add_h1("PART 11: 5–7 MINUTE DEMONSTRATION SCRIPT")
    add_p("A suggested presentation script for the live demonstration:")

    add_h2("Minute 0:00 - 1:00: Introduction")
    add_p(
        "\"Good morning, respected external examiner and faculty members. My name is Farhan Ahmed Siddique, and alongside my project partner Adesh Pal, "
        "under the guidance of Dr Aakanshi Gupta, we present our B.Tech Minor Project: DeepSatVision: AI-Based Land Use Classification from Sentinel-2 Images.\n\n"
        "Accurate Land Use and Land Cover monitoring is essential for agricultural management, urban planning, and ecological conservation. "
        "The objective of DeepSatVision is to evaluate whether deep residual networks trained from scratch provide tangible classification gains "
        "over lightweight baseline convolutional architectures on low-resolution satellite patches.\""
    )

    add_h2("Minute 1:00 - 2:00: Dataset Explorer")
    add_p(
        "\"Navigating to the Dataset Explorer: Our project uses the EuroSAT RGB benchmark dataset, consisting of 27,000 georeferenced Sentinel-2 "
        "satellite image patches across 10 distinct land cover classes. Each patch has a native resolution of 64x64 pixels with a 10-meter ground "
        "sampling distance, covering roughly 0.4 square kilometers.\n\n"
        "We partitioned the data using a stratified 70% training, 20% validation, and 10% test split. To prepare the imagery, we calculated exact "
        "channel-wise mean and standard deviation vectors across the dataset to apply Z-score normalization. In the training pipeline, we implemented "
        "stochastic horizontal flips, vertical flips, and small rotations via an optimized tf.data pipeline with memory prefetching.\""
    )

    add_h2("Minute 2:00 - 3:30: Model Architectures")
    add_p(
        "\"Under Model Architectures: We implemented and benchmarked two distinct neural network architectures:\n\n"
        "First, a Custom Baseline CNN with 111,946 parameters. It uses three sequential convolutional blocks with 32, 64, and 128 filters, each paired with "
        "Batch Normalization, ReLU, and MaxPooling, followed by Global Average Pooling and a 128-neuron dense layer with 30% dropout.\n\n"
        "Second, a full 18-layer Residual Network (ResNet-18) with 11.19 million parameters, implemented entirely from scratch using the Keras Functional API.\n\n"
        "It is important to emphasize that ResNet-18 was not initialized with ImageNet pretrained weights. It was trained completely from scratch under "
        "identical training conditions to test how residual skip connections perform when learning remote sensing features directly.\""
    )

    add_h2("Minute 3:30 - 4:30: Performance Analytics")
    add_p(
        "\"Looking at the Performance Analysis tab: Both models were trained for 20 epochs using the Adam optimizer with an initial learning rate of 0.001 "
        "and sparse categorical cross-entropy loss.\n\n"
        "Looking at the empirical results on our 2,700-image held-out test split:\n"
        "• The Baseline CNN achieved 91.11% test accuracy and a test loss of 0.2627.\n"
        "• ResNet-18 achieved 94.04% test accuracy and a test loss of 0.1737.\n\n"
        "This represents an absolute improvement of +2.93 percentage points and reduces total test errors from 240 down to 161 — a 32.9% reduction in errors.\n\n"
        "Looking at the confusion matrix, water bodies such as SeaLake achieved the highest recall at 98.33%, while Permanent Crops proved the most challenging "
        "at 89.2% due to visual similarities between orchard tree rows and natural meadows.\""
    )

    add_h2("Minute 4:30 - 5:30: Live Classification Demonstration")
    add_p(
        "\"Demonstrating live classification: We can select a sample tile from the EuroSAT dataset — for instance, a SeaLake tile — choose ResNet-18, "
        "and run classification. The FastAPI backend returns the prediction in under 30 milliseconds with near-100% confidence.\n\n"
        "If we test a more ambiguous scene, like PermanentCrop, we can observe the full probability distribution, showing secondary probabilities "
        "for HerbaceousVegetation, reflecting the challenge of separating crop rows from grassland.\""
    )

    add_h2("Minute 5:30 - 6:30: Conclusion & Scope")
    add_p(
        "\"In conclusion, DeepSatVision confirms that deep residual connections provide a measurable performance advantage for satellite image classification, "
        "even on small 64x64 patches trained without transfer learning.\n\n"
        "For our upcoming B.Tech Major Project, we plan to extend this pipeline in four directions:\n"
        "1. Ingesting all 13 Sentinel-2 multi-spectral bands, including Near-Infrared and Red-Edge.\n"
        "2. Moving from patch-level classification to dense pixel-wise semantic segmentation using U-Net.\n"
        "3. Exploring Vision Transformers (ViT) and foundation models.\n"
        "4. Incorporating Explainable AI using Grad-CAM heatmaps to visualize feature activations.\n\n"
        "Thank you. We are now ready for your questions.\""
    )

    # =========================================================================
    # PART 12: EXTERNAL EXAMINER VIVA VOCE QUESTIONS & ANSWERS
    # =========================================================================
    add_h1("PART 12: 18 HIGH-PROBABILITY VIVA VOCE QUESTIONS & ANSWERS")
    add_p("A curated set of 18 technical questions commonly asked by university external examiners, with recommended answers:")

    qa_list = [
        ("Q1: Why did you train ResNet-18 from scratch instead of using pretrained ImageNet weights?",
         "Using pretrained ImageNet weights would introduce transfer learning, making it difficult to isolate whether performance gains "
         "came from the residual architecture or from pretraining on 1.4 million natural photographs. Natural images have very different spatial "
         "characteristics than top-down nadir satellite images. By implementing and training ResNet-18 from scratch with the same initialization seed, "
         "dataset splits, and optimizer as our baseline CNN, we ensured a fair, controlled comparison of the architectural impact of residual connections."),
        
        ("Q2: What is the degradation problem in deep neural networks, and how does ResNet solve it?",
         "The degradation problem refers to the empirical finding that as plain deep networks grow deeper, training accuracy saturates and degrades, "
         "not because of overfitting, but because the optimization landscape becomes difficult to navigate. ResNet addresses this by reframing the learning task: "
         "instead of fitting an unreferenced mapping H(x), layers fit a residual mapping F(x) = H(x) - x, making the output H(x) = F(x) + x. "
         "During backpropagation, the identity shortcut provides a clean gradient path: dL/dx = (dL/dH) * (dF/dx + 1). Even if layer gradients vanish, "
         "the +1 term preserves gradient flow back to the initial layers."),

        ("Q3: When is a projection shortcut used in a residual block?",
         "A projection shortcut is required whenever a residual block alters the spatial dimensions (via stride > 1) or changes the number of channels. "
         "Because residual addition F(x) + x is element-wise, the dimensions of F(x) and x must match. A 1x1 convolution with matching stride and filters "
         "is applied to the shortcut path to align spatial size and channel depth."),

        ("Q4: Why did you use Global Average Pooling instead of a Flatten layer before the classifier?",
         "A Flatten layer connects every feature map pixel to dense units, generating a large number of parameters (e.g., 8 x 8 x 128 = 8,192 x 128 = ~1 million weights), "
         "which increases memory usage and overfitting risk. Global Average Pooling condenses each H x W feature map into a single average scalar, producing a compact "
         "128-dimensional vector. This enforces structural feature representation and reduces parameter count."),

        ("Q5: Why did you use Batch Normalization, and what do its non-trainable parameters represent?",
         "Batch Normalization standardizes intermediate activations across the mini-batch to have zero mean and unit variance, which stabilizes training and allows "
         "higher learning rates. Each channel has 4 parameters: gamma (scale), beta (shift), running mean mu, and running variance sigma^2. The running mean and "
         "variance are updated via exponential moving averages during training rather than gradient descent, which is why they appear as non-trainable parameters "
         "in the model summary."),

        ("Q6: What is the physical spatial resolution of EuroSAT imagery?",
         "EuroSAT images have a Ground Sampling Distance of 10 meters per pixel. Each 64x64 patch covers a physical ground area of 640m x 640m, or approximately 0.41 square kilometers."),

        ("Q7: Why did you perform channel-wise Z-score normalization instead of simple min-max scaling to [0, 1]?",
         "Min-max scaling divides pixel values by 255.0 to map them to [0, 1], but satellite images often exhibit skewed lighting and atmospheric reflectance across "
         "different channels. Z-score normalization uses the precomputed dataset means [0.3484, 0.3824, 0.4085] and standard deviations [0.2102, 0.1413, 0.1186] "
         "to center each channel around zero with unit variance. This keeps activation inputs balanced across channels and helps gradient descent converge smoothly."),

        ("Q8: Why is vertical flipping valid for satellite imagery but often avoided for natural image datasets like CIFAR-10 or ImageNet?",
         "In natural photographic datasets, images obey gravity and orientation constraints — an upside-down car or dog rarely occurs in real scenarios. Satellite imagery "
         "is captured from an orthogonal, nadir perspective looking straight down. Land cover classes possess rotational symmetry: a river, highway, or forest patch "
         "remains semantically identical regardless of orientation."),

        ("Q9: What is data leakage, and how did you prevent it?",
         "Data leakage occurs when information from outside the training dataset influences model training. We prevented this by splitting the dataset into 70% train, "
         "20% validation, and 10% test splits before training. Augmentation was applied strictly to the training split, and normalization statistics were frozen "
         "from initial dataset analysis rather than recomputed across validation or test batches."),

        ("Q10: What is the difference between Sparse Categorical Cross-Entropy and standard Categorical Cross-Entropy?",
         "Both compute cross-entropy loss between predicted probabilities and target labels. Categorical Cross-Entropy requires targets to be one-hot encoded vectors "
         "(e.g., [0, 0, 1, 0]), which consumes extra memory for large batches. Sparse Categorical Cross-Entropy accepts integer class indices directly (e.g., 2), "
         "calculating the loss only at that index, which saves memory and avoids unnecessary one-hot conversions."),

        ("Q11: How does the Adam optimizer work?",
         "Adam (Adaptive Moment Estimation) combines the advantages of Momentum and RMSprop. It maintains two moving averages per parameter: the first moment "
         "(mean of past gradients, providing momentum) and the second moment (uncentered variance of past gradients, adapting the step size per parameter). "
         "This helps it navigate plateaus and sparse gradients effectively."),

        ("Q12: How can you tell if a model is overfitting from its training and validation curves?",
         "Overfitting is indicated by a divergence between the training and validation curves. If training loss continues to decrease and training accuracy increases "
         "toward 100%, while validation loss starts rising and validation accuracy plateaus or drops, the model is memorizing training samples rather than generalizing. "
         "In our training logs, both training and validation losses decreased smoothly together, showing stable generalization."),

        ("Q13: Why is Accuracy alone not sufficient for evaluating multiclass classification?",
         "Accuracy measures overall correct predictions over total predictions, but it can be misleading if class distributions are imbalanced or if errors carry "
         "different consequences. For example, a model could achieve 90% accuracy on an imbalanced dataset by always predicting the majority class. Evaluating Macro "
         "Precision, Recall, and F1-score ensures we monitor performance on every class equally."),

        ("Q14: Explain the difference between Macro Average and Weighted Average.",
         "Macro Average calculates the metric for each class independently and takes the unweighted arithmetic mean: (1/K) * sum(M_i). This treats every class with "
         "equal importance. Weighted Average weights each class's metric by its support (the number of true instances in that class). Macro average is better for "
         "highlighting poor performance on smaller classes."),

        ("Q15: Looking at your confusion matrix, which class was the most difficult to classify, and why?",
         "PermanentCrop was the most challenging class, achieving the lowest recall (89.2% in ResNet-18). In a 64x64 patch at 10-meter resolution, vineyards and orchards "
         "often have bare soil or grass between structured tree rows. As a result, the model sometimes confused them with HerbaceousVegetation or AnnualCrop."),

        ("Q16: How does the communication flow between your React frontend and FastAPI backend during live classification?",
         "When a user selects a tile or uploads an image, React bundles the image data and selected model identifier into a FormData payload and issues an asynchronous "
         "HTTP POST request to /api/predict. FastAPI receives the request, parses the image with Pillow, resizes and normalizes the tensor to match the training pipeline, "
         "runs the forward pass through the pre-loaded Keras model, and returns a JSON response containing the predicted class, confidence percentage, latency, and Softmax "
         "probabilities. React then parses this response and renders the prediction badge and probability bars."),

        ("Q17: Why is it important to load the model once at backend startup rather than inside the /api/predict route?",
         "Loading a 134MB Keras model from disk requires deserializing the computational graph and allocating GPU/CPU memory, which takes 1.5 to 3 seconds per call. "
         "By loading models into RAM once during server startup using an asynchronous lifespan context manager, the models remain warm in memory. Incoming requests "
         "can run inference directly, keeping response latency under 30–50 milliseconds."),

        ("Q18: What are the primary technical limitations of your current Minor Project work?",
         "We acknowledge three main limitations: First, we used only the 3 visible RGB bands; incorporating the remaining 10 multi-spectral Sentinel-2 bands (like Near-Infrared "
         "and Red-Edge) could improve class separation. Second, our pipeline performs patch-level scene classification (64x64) rather than dense pixel-wise semantic segmentation "
         "across entire satellite landscapes. Third, our models evaluate single static acquisitions without temporal time-series analysis to account for seasonal variations.")
    ]

    for q, a in qa_list:
        add_h2(q)
        add_p(a)

    # Save document
    doc.save(output_path)
    print(f"[+] Successfully generated comprehensive viva document at: {output_path}")

if __name__ == "__main__":
    out_file = r"c:\PROJECTS\DeepSatVision\DeepSatVision_Viva_Preparation_Master_Guide.docx"
    build_viva_document(out_file)
