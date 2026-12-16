import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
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

def format_table(table, col_widths, header_bg="1E3A8A", alt_bg="F8FAFC"):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(table.rows):
        is_header = (i == 0)
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        for j, cell in enumerate(row.cells):
            cell.width = col_widths[j]
            set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
            if is_header:
                set_cell_background(cell, header_bg)
                for paragraph in cell.paragraphs:
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    for run in paragraph.runs:
                        run.font.bold = True
                        run.font.color.rgb = RGBColor(255, 255, 255)
                        run.font.size = Pt(8.5)
                        run.font.name = "Times New Roman"
            else:
                if i % 2 == 1:
                    set_cell_background(cell, "FFFFFF")
                else:
                    set_cell_background(cell, alt_bg)
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.font.size = Pt(8.5)
                        run.font.name = "Times New Roman"
                        run.font.color.rgb = RGBColor(30, 41, 59)

def generate_updated_paper_docx(out_path):
    doc = Document()
    
    # 0.75-inch margins (standard IEEE paper format)
    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    def add_p(text, align=WD_ALIGN_PARAGRAPH.LEFT, bold=False, italic=False, size=10, before=0, after=4, line_spacing=1.05):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(before)
        p.paragraph_format.space_after = Pt(after)
        p.paragraph_format.line_spacing = line_spacing
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = RGBColor(15, 23, 42)
        return p

    def add_heading_1(title):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(title)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_heading_2(title):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(title)
        r.font.name = "Times New Roman"
        r.font.size = Pt(9.5)
        r.font.italic = True
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_body(text, indent=True):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.05
        if indent:
            p.paragraph_format.first_line_indent = Inches(0.2)
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(30, 41, 59)
        return p

    # Top metadata
    add_p("XXX-X-XXXX-XXXX-X/XX/$XX.00 ©20XX IEEE", size=8, after=8)
    
    # Paper Title
    add_p("DeepSatVision: AI-Based Land Use Classification from Sentinel-2 Images", 
          align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=18, before=4, after=8)

    # Authors Table (Side by Side)
    author_table = doc.add_table(rows=1, cols=2)
    author_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    aw = [Inches(3.5), Inches(3.5)]
    for j, cell in enumerate(author_table.rows[0].cells):
        cell.width = aw[j]
        set_cell_margins(cell, 20, 20, 40, 40)
        
    p_a1 = author_table.rows[0].cells[0].paragraphs[0]
    p_a1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_a1.paragraph_format.space_after = Pt(2)
    p_a1.paragraph_format.line_spacing = 1.05
    r = p_a1.add_run("Farhan Ahmed Siddique\nDept. of Computer Science and Engineering (Data Science)\nAmity School of Engineering and Technology, Amity University\nNoida, India\nfarhan.ahmed@amity.edu")
    r.font.name = "Times New Roman"
    r.font.size = Pt(9)

    p_a2 = author_table.rows[0].cells[1].paragraphs[0]
    p_a2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_a2.paragraph_format.space_after = Pt(2)
    p_a2.paragraph_format.line_spacing = 1.05
    r2 = p_a2.add_run("Adesh Pal\nDept. of Computer Science and Engineering (Data Science)\nAmity School of Engineering and Technology, Amity University\nNoida, India\nadesh.pal@amity.edu")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(9)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Abstract
    p_abs = doc.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs.paragraph_format.space_before = Pt(4)
    p_abs.paragraph_format.space_after = Pt(4)
    p_abs.paragraph_format.line_spacing = 1.05
    r_ab = p_abs.add_run("Abstract—")
    r_ab.font.name = "Times New Roman"
    r_ab.font.bold = True
    r_ab.font.size = Pt(9)
    r_ab_text = p_abs.add_run(
        "This paper presents a controlled experimental comparison between a custom baseline Convolutional Neural Network (CNN) "
        "and a ResNet-18 architecture, both implemented and trained entirely from scratch without pretrained weights, for 10-class "
        "Land Use and Land Cover (LULC) classification on the EuroSAT RGB dataset. The dataset comprises 27,000 Sentinel-2 satellite "
        "image patches partitioned into 18,900 training (70%), 5,400 validation (20%), and 2,700 held-out test images (10%). "
        "An optimized TensorFlow/Keras data pipeline was engineered using dataset-specific channel-wise RGB normalization statistics "
        "(μ = [0.3484, 0.3824, 0.4085], σ = [0.2102, 0.1413, 0.1186]) and training-time geometric augmentations. "
        "On the independent 2,700-image test set, the Baseline CNN (111,946 parameters) achieved a test accuracy of 91.11%, "
        "a test loss of 0.2627, macro precision of 91.53%, macro recall of 90.86%, and macro F1-score of 90.92%, with 240 misclassifications. "
        "In contrast, the from-scratch ResNet-18 (11,191,242 parameters) achieved a test accuracy of 94.04%, a test loss of 0.1737, "
        "macro precision of 93.89%, macro recall of 94.00%, and macro F1-score of 93.92%, with only 161 misclassifications. "
        "This demonstrates a +2.93 percentage point accuracy improvement and a 32.9% reduction in total test errors (79 fewer misclassifications). "
        "A complete class-wise evaluation reveals that SeaLake achieved the highest recall (98.33%), while PermanentCrop proved the most challenging (89.20% recall) "
        "due to subtle grid-row patterns overlapping with herbaceous vegetation. Finally, both models were operationalized into a production-grade full-stack "
        "web platform featuring an asynchronous FastAPI inference engine (<35 ms latency) and an interactive React 18 dashboard for live validation."
    )
    r_ab_text.font.name = "Times New Roman"
    r_ab_text.font.size = Pt(9)

    # Keywords
    p_kw = doc.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw.paragraph_format.space_before = Pt(2)
    p_kw.paragraph_format.space_after = Pt(10)
    r_kwb = p_kw.add_run("Keywords—")
    r_kwb.font.name = "Times New Roman"
    r_kwb.font.bold = True
    r_kwb.font.size = Pt(9)
    r_kwt = p_kw.add_run("Land Use and Land Cover (LULC), EuroSAT, Sentinel-2, Convolutional Neural Network, ResNet-18, residual learning, from-scratch training, remote sensing, FastAPI, full-stack deployment")
    r_kwt.font.name = "Times New Roman"
    r_kwt.font.size = Pt(9)

    # SECTION I: INTRODUCTION
    add_heading_1("I. INTRODUCTION")
    add_body(
        "Automated interpretation of satellite imagery has become imperative as Earth-observation constellations such as the European Space Agency's (ESA) "
        "Sentinel-2 mission generate massive continuous data volumes. Land Use and Land Cover (LULC) classification assigns categorical semantic labels "
        "— such as forests, agricultural crops, waterways, or residential settlements — to terrestrial surface footprints. Precise LULC mapping serves critical societal "
        "functions in environmental monitoring, deforestation accounting, municipal urban planning, food security estimation, and disaster management. "
        "Traditional visual interpretation and manual surveys cannot scale to continental satellite archives, necessitating automated learning-based computer vision frameworks."
    )
    add_body(
        "Convolutional Neural Networks (CNNs) have emerged as the standard methodology for image-based LULC classification due to their intrinsic capacity to learn "
        "hierarchical spatial representations directly from raw pixel tensors. However, a foundational research question remains: does a deep residual architecture "
        "provide measurable classification gains over a well-tuned compact CNN baseline when both are trained entirely from scratch under identical preprocessing, "
        "split partitions, and optimization regimes, without relying on transfer learning from natural image datasets such as ImageNet?"
    )
    add_body(
        "This study addresses that question directly using the EuroSAT benchmark. Two neural architectures were designed, trained, and benchmarked: a lightweight "
        "custom Baseline CNN and an 18-layer Residual Network (ResNet-18) implemented from scratch. Both models operate under an identical RGB data pipeline, "
        "stratified splits (18,900 train, 5,400 val, 2,700 test), Adam optimization, and 20-epoch budgets, providing a controlled comparison of their representational capabilities."
    )
    add_body(
        "The core contributions of this paper are: (i) rigorous exploratory data analysis and extraction of global RGB channel statistics on EuroSAT; "
        "(ii) construction of a high-throughput, multi-threaded TensorFlow/Keras tf.data preprocessing pipeline; (iii) end-to-end implementation and training of a compact "
        "Baseline CNN (111.9K parameters); (iv) complete architectural synthesis and from-scratch training of ResNet-18 (11.19M parameters) using residual skip connections "
        "without ImageNet weights; (v) empirical benchmarking on an independent 2,700-image test set, demonstrating a +2.93 pp accuracy boost and a 32.9% error reduction; "
        "(vi) detailed class-wise confusion matrix and error pattern analysis across all 10 LULC categories; and (vii) engineering and deployment of an asynchronous "
        "FastAPI REST backend and React 18 dashboard enabling real-time (<35 ms) satellite tile inference."
    )

    # SECTION II: RELATED WORK
    add_heading_1("II. RELATED WORK")
    add_body(
        "Helber et al. [1] introduced the EuroSAT dataset as a benchmark for Sentinel-2 land-use and land-cover classification and established initial deep-learning baselines. "
        "He et al. [2] introduced residual learning through identity shortcut connections, resolving the vanishing gradient and degradation problems that historically prevented "
        "effective training of very deep convolutional networks. Naushad et al. [3] demonstrated the benefits of transfer learning on RGB EuroSAT using pretrained VGG16 and Wide Residual Networks. "
        "Jagannathan et al. [4] deployed an Inception-ResNetV2 and UNet ensemble for multi-year Sentinel-2 classification, while Gundla et al. [5] investigated ResNet-50 with explainability on EuroSAT. "
        "Çelik and Çelik [6] evaluated ResNet-101 with specialized feature-processing modules on EuroSAT. Yassine et al. [7] proved that Sentinel-2 spectral bands beyond RGB provide richer discriminant power. "
        "Kunwar and Ferdush [8] reported high accuracy from transfer-learned backbones on RGB EuroSAT. Adegun et al. [9] presented an extensive experimental survey of deep CNNs and vision transformers on remote sensing benchmarks, "
        "and Khan et al. [10] explored transformer-based LULC classification with Grad-CAM explainability."
    )
    add_body(
        "Recent research continues to explore multispectral inputs, lightweight topologies, and hybrid models. Chachra et al. [11] introduced a lightweight 4-band RGB-NIR CNN on EuroSAT, "
        "while Advaith et al. [12] leveraged multi-sensor data with a SegFormer transformer architecture. Jocea et al. [13] systematically reviewed Sentinel-2 LULC literature, highlighting the operational gap "
        "between benchmark evaluation and real-world deployment. Marzougui et al. [14] applied Inception-V3 for spatial pattern modeling on EuroSAT. Salahuddin et al. [15] provided a comparative evaluation of "
        "classical machine learning techniques (SVM, Random Forest) on EuroSAT RGB. Heidari et al. [16] demonstrated 3D CNNs for land-cover change detection using Sentinel-2 temporal stacks, "
        "which was complemented by [17] studying 3D spatial-spectral convolutions under sparse supervision. Kumar et al. [18] evaluated transfer-learned ConvNeXt variants, while Raut and Tomar [19] "
        "compared multi-resolution deep architectures. Notably, Dwivedi et al. [20] presented a controlled study of ResNet-18 on EuroSAT, evaluating the interaction of architecture and spectral depth."
    )
    add_body(
        "While prior works achieve high accuracy through transfer learning from ImageNet or expanded spectral bands, few systematically analyze whether residual skip connections provide genuine structural "
        "advantages when trained strictly from scratch on low-resolution (64×64) satellite patches. Natural images from ImageNet possess vastly different statistical, perspective, and scale properties than nadir satellite scenes. "
        "Our work addresses this empirical gap with a strictly controlled from-scratch benchmark paired with full-stack operational deployment."
    )

    # SECTION III: DATASET AND PREPROCESSING
    add_heading_1("III. DATASET AND PREPROCESSING")
    add_heading_2("A. EuroSAT Dataset Specification")
    add_body(
        "The EuroSAT benchmark [1] comprises 27,000 georeferenced image patches extracted from Sentinel-2 satellite acquisitions over 34 European countries. "
        "Each patch has a spatial dimension of 64×64 pixels across three optical spectral bands: Band 4 (Red, ~665 nm), Band 3 (Green, ~560 nm), and Band 2 (Blue, ~490 nm). "
        "With a Ground Sampling Distance (GSD) of 10 meters per pixel, every image encompasses a physical ground footprint of 640 m × 640 m (0.4096 km²)."
    )
    
    add_heading_2("B. LULC Classes and Semantic Challenges")
    add_body(
        "The dataset spans ten distinct categories: AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River, and SeaLake. "
        "These categories encompass both natural biophysical covers and anthropogenic structures. Certain class pairs exhibit high inter-class visual similarity: "
        "PermanentCrop (orchards, vineyards) often exhibits exposed soil and grass between tree rows, causing severe spectral overlap with AnnualCrop and HerbaceousVegetation. "
        "Similarly, narrow Rivers and asphalt Highways exhibit comparable linear spatial geometries when traversing complex terrain."
    )

    add_heading_2("C. Stratified Dataset Partitioning")
    add_body(
        "To guarantee experimental reproducibility and prevent data leakage, the 27,000 patches were partitioned via stratified sampling using a fixed seed (SEED = 42). "
        "The dataset was split into: (i) Training set: 18,900 images (70.0%) utilized for gradient backpropagation; (ii) Validation set: 5,400 images (20.0%) "
        "used for learning rate scheduling, model checkpointing, and early stopping; and (iii) Test set: 2,700 images (10.0%) strictly sequestered for final unbiased evaluation."
    )

    add_heading_2("D. Exploratory Data Analysis & Standardization Pipeline")
    add_body(
        "Prior to model training, exploratory analysis was conducted across all 27,000 images to verify data integrity and compute global per-channel RGB statistical vectors. "
        "Because atmospheric attenuation and ground reflectance create uneven spectral distributions, raw integer pixels [0, 255] were converted to float32 [0.0, 1.0] and "
        "standardized using channel-wise Z-score normalization: X_norm = (X - μ_c) / σ_c."
    )

    # Table I: RGB Normalization Statistics
    add_p("TABLE I. COMPUTED EUROSAT RGB NORMALIZATION CONSTANTS", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=8.5, before=4, after=3)
    t1 = doc.add_table(rows=4, cols=3)
    t1_w = [Inches(2.0), Inches(2.2), Inches(2.2)]
    format_table(t1, t1_w, header_bg="1E293B")
    t1.rows[0].cells[0].paragraphs[0].text = "Spectral Channel"
    t1.rows[0].cells[1].paragraphs[0].text = "Mean (μ)"
    t1.rows[0].cells[2].paragraphs[0].text = "Standard Deviation (σ)"
    t1.rows[1].cells[0].paragraphs[0].text = "Red (Band 4, 665 nm)"
    t1.rows[1].cells[1].paragraphs[0].text = "0.3484"
    t1.rows[1].cells[2].paragraphs[0].text = "0.2102"
    t1.rows[2].cells[0].paragraphs[0].text = "Green (Band 3, 560 nm)"
    t1.rows[2].cells[1].paragraphs[0].text = "0.3824"
    t1.rows[2].cells[2].paragraphs[0].text = "0.1413"
    t1.rows[3].cells[0].paragraphs[0].text = "Blue (Band 2, 490 nm)"
    t1.rows[3].cells[1].paragraphs[0].text = "0.4085"
    t1.rows[3].cells[2].paragraphs[0].text = "0.1186"

    add_body(
        "A multi-threaded tf.data.Dataset pipeline was implemented. Training data underwent stochastic spatial augmentations: horizontal flips (p=0.5), "
        "vertical flips (p=0.5), and random rotations up to ±18° (factor = 0.05, fill_mode = 'reflect'). Satellite imagery captured from nadir orientation possesses "
        "rotational symmetry, making full 2D geometric augmentation physically sound. To eliminate hardware I/O bottlenecks, parallel CPU mapping (AUTOTUNE) "
        "and memory prefetching were incorporated, ensuring full GPU/CPU execution overlap."
    )

    # SECTION IV: METHODOLOGY & MODEL ARCHITECTURES
    add_heading_1("IV. METHODOLOGY & MODEL ARCHITECTURES")
    add_heading_2("A. Custom Baseline CNN Architecture")
    add_body(
        "The Baseline CNN is a compact sequential architecture comprising three convolutional blocks followed by a dense classification head. "
        "Block 1 contains 32 filters (3×3), Block 2 contains 64 filters (3×3), and Block 3 contains 128 filters (3×3), all using stride 1 and 'same' padding. "
        "Each convolution is immediately succeeded by Batch Normalization, Rectified Linear Unit (ReLU) activation, and MaxPooling2D (2×2, stride 2), "
        "downsampling the feature maps from 64×64 → 32×32 → 16×16 → 8×8. The classifier head applies GlobalAveragePooling2D, reducing the 8×8×128 tensor "
        "to a 128-dimensional feature vector, followed by a Dense layer with 128 units (ReLU), Dropout (rate = 0.30) for regularization, and a 10-unit Dense "
        "output layer with Softmax activation. The Baseline CNN comprises exactly 111,946 parameters (111,498 trainable, 448 non-trainable Batch Normalization parameters)."
    )

    add_heading_2("B. ResNet-18 Implementation (From Scratch)")
    add_body(
        "ResNet-18 [2] incorporates residual learning by reformulating stacked layers to fit a residual mapping F(x) = H(x) - x, producing the final block output "
        "H(x) = F(x) + x. This identity shortcut bypasses intermediate transformations, providing an unimpeded gradient highway during backpropagation: "
        "∂L/∂x = (∂L/∂H)(∂F/∂x + 1), which prevents gradient decay across deep layers."
    )
    add_body(
        "The implemented ResNet-18 was constructed entirely from scratch using the Keras Functional API. The network begins with a stem stage: Conv2D (64 filters, 7×7, stride 2, same padding), "
        "followed by Batch Normalization, ReLU, and MaxPooling2D (3×3, stride 2), producing an initial 16×16×64 representation. This is followed by four residual stages, "
        "each housing two BasicBlocks (each block containing two 3×3 convolutions with Batch Normalization and ReLU):"
    )
    add_body(
        "• Stage 1: Two BasicBlocks with 64 filters (stride 1). Dimensions remain 16×16×64 using identity shortcuts.\n"
        "• Stage 2: Two BasicBlocks with 128 filters. Block 1 downsamples via stride 2 to 8×8×128, utilizing a 1×1 projection shortcut (Conv2D with 128 filters, stride 2, BatchNorm) "
        "to match tensor dimensions for element-wise addition.\n"
        "• Stage 3: Two BasicBlocks with 256 filters. Block 1 downsamples via stride 2 to 4×4×256 with a 1×1 projection shortcut.\n"
        "• Stage 4: Two BasicBlocks with 512 filters. Block 1 downsamples via stride 2 to 2×2×512 with a 1×1 projection shortcut."
    )
    add_body(
        "The model terminates in a GlobalAveragePooling2D layer collapsing the 2×2×512 feature maps into a 512-dimensional vector, feeding directly into a 10-unit Softmax classifier. "
        "The architecture totals 11,191,242 parameters (11,181,642 trainable, 9,600 non-trainable). Crucially, no ImageNet weights were used; all weights were randomly initialized."
    )

    add_heading_2("C. Training Protocol and Hyperparameters")
    add_body(
        "Both models were trained using identical hyperparameter configurations: Adam optimizer (initial learning rate = 0.001, β₁ = 0.9, β₂ = 0.999), "
        "Sparse Categorical Cross-Entropy loss, mini-batch size of 32 (591 steps per epoch), and a maximum budget of 20 epochs. "
        "Three callbacks governed training: (i) ModelCheckpoint monitoring validation loss to serialize only optimal weights; "
        "(ii) ReduceLROnPlateau (factor = 0.2, patience = 3, min_lr = 1e-6) to drop the learning rate when loss plateaus; and "
        "(iii) EarlyStopping (patience = 5) with best weight restoration."
    )

    # SECTION V: EXPERIMENTAL RESULTS AND BENCHMARKING
    add_heading_1("V. EXPERIMENTAL RESULTS AND BENCHMARKING")
    add_heading_2("A. Overall Test-Set Benchmark Comparison")
    add_body(
        "Following training, both optimal checkpoints were evaluated on the held-out test partition of 2,700 images. "
        "Table II summarizes the primary quantitative metrics."
    )

    # Table II: Final Test Benchmark
    add_p("TABLE II. COMPREHENSIVE BENCHMARK RESULTS ON HELD-OUT TEST DATASET (2,700 SAMPLES)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=8.5, before=4, after=3)
    t2 = doc.add_table(rows=3, cols=7)
    t2_w = [Inches(1.5), Inches(0.9), Inches(0.9), Inches(0.9), Inches(0.9), Inches(0.9), Inches(1.0)]
    format_table(t2, t2_w, header_bg="1E3A8A")
    headers_t2 = ["Model Architecture", "Test Accuracy", "Test Loss", "Macro Precision", "Macro Recall", "Macro F1", "Misclassifications"]
    for j, h in enumerate(headers_t2):
        t2.rows[0].cells[j].paragraphs[0].text = h
    
    t2.rows[1].cells[0].paragraphs[0].text = "Baseline CNN (Scratch)"
    t2.rows[1].cells[1].paragraphs[0].text = "91.11%"
    t2.rows[1].cells[2].paragraphs[0].text = "0.2627"
    t2.rows[1].cells[3].paragraphs[0].text = "91.53%"
    t2.rows[1].cells[4].paragraphs[0].text = "90.86%"
    t2.rows[1].cells[5].paragraphs[0].text = "90.92%"
    t2.rows[1].cells[6].paragraphs[0].text = "240 / 2,700"

    t2.rows[2].cells[0].paragraphs[0].text = "ResNet-18 (Scratch)"
    t2.rows[2].cells[1].paragraphs[0].text = "94.04%"
    t2.rows[2].cells[2].paragraphs[0].text = "0.1737"
    t2.rows[2].cells[3].paragraphs[0].text = "93.89%"
    t2.rows[2].cells[4].paragraphs[0].text = "94.00%"
    t2.rows[2].cells[5].paragraphs[0].text = "93.92%"
    t2.rows[2].cells[6].paragraphs[0].text = "161 / 2,700"

    add_body(
        "ResNet-18 outperformed the Baseline CNN across all metrics, achieving a +2.93 percentage point gain in test accuracy (94.04% vs 91.11%) "
        "and a 33.9% reduction in test loss (0.1737 vs 0.2627). In absolute terms, ResNet-18 reduced misclassified test images from 240 down to 161, "
        "representing a 32.9% reduction in total classification error (79 fewer errors). The lower test loss indicates substantially improved probability calibration "
        "and reduced overconfidence on ambiguous boundary scenes."
    )

    add_heading_2("B. Class-Wise Performance Analysis")
    add_body(
        "Table III details the per-class precision, recall, and F1-score breakdown for ResNet-18 on the independent test set."
    )

    # Table III: ResNet-18 Class-wise Breakdown
    add_p("TABLE III. PER-CLASS CLASSIFICATION REPORT FOR RESNET-18 (TEST SPLIT, N=2,700)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=8.5, before=4, after=3)
    t3 = doc.add_table(rows=11, cols=5)
    t3_w = [Inches(1.8), Inches(1.3), Inches(1.3), Inches(1.3), Inches(1.3)]
    format_table(t3, t3_w, header_bg="1E293B")
    headers_t3 = ["LULC Category", "Precision", "Recall", "F1-Score", "Test Support"]
    for j, h in enumerate(headers_t3):
        t3.rows[0].cells[j].paragraphs[0].text = h

    class_perf = [
        ("AnnualCrop", "95.53%", "92.67%", "94.08%", "300"),
        ("Forest", "98.25%", "93.67%", "95.90%", "300"),
        ("HerbaceousVegetation", "92.23%", "91.00%", "91.61%", "300"),
        ("Highway", "91.60%", "96.00%", "93.75%", "250"),
        ("Industrial", "95.14%", "94.00%", "94.57%", "250"),
        ("Pasture", "90.95%", "95.50%", "93.17%", "200"),
        ("PermanentCrop", "89.56%", "89.20%", "89.38%", "250"),
        ("Residential", "93.02%", "97.67%", "95.28%", "300"),
        ("River", "94.26%", "92.00%", "93.12%", "250"),
        ("SeaLake", "98.33%", "98.33%", "98.33%", "300")
    ]
    for row_idx, row in enumerate(class_perf, start=1):
        for col_idx, text in enumerate(row):
            t3.rows[row_idx].cells[col_idx].paragraphs[0].text = text

    add_body(
        "Analysis of Table III and the confusion matrices highlights key physical phenomena: "
        "(i) SeaLake achieved the highest performance (98.33% F1-score), owing to deep water bodies absorbing near-infrared and visible red radiation, "
        "creating distinct low-reflectance signatures; (ii) Forest achieved 98.25% precision and 95.90% F1, demonstrating robust canopy texture discrimination; "
        "(iii) Highway and Residential achieved exceptional recall (96.00% and 97.67% respectively), proving ResNet-18 effectively captured linear corridors "
        "and high spatial-frequency roof tiles; (iv) PermanentCrop was the most challenging category, exhibiting the lowest recall (89.20%) and lowest F1 (89.38%). "
        "Visual inspection confirms that young orchards and vineyards expose underlying soil and grasses between orderly rows, inducing systematic confusion with "
        "HerbaceousVegetation and AnnualCrop at 10-meter ground resolution."
    )

    # SECTION VI: FULL-STACK DEPLOYMENT
    add_heading_1("VI. SYSTEM ARCHITECTURE & FULL-STACK DEPLOYMENT")
    add_body(
        "To bridge the gap between offline model evaluation and practical utility, DeepSatVision was integrated into a production-ready, full-stack demonstration platform. "
        "The system architecture comprises two decoupled layers:"
    )
    add_body(
        "1) Asynchronous FastAPI REST Backend: Implemented in Python using FastAPI and Uvicorn. To eliminate inference delays, an asynchronous lifespan handler "
        "preloads both trained Keras checkpoints (models/best_baseline_cnn.keras and models/best_resnet18.keras) into server memory at initialization. "
        "The primary prediction endpoint (/api/predict) accepts multipart image payloads or local tile references, validates tensor formats, executes PIL decoding, "
        "applies identical Z-score normalization, executes the forward pass, and returns the top predicted class, confidence percentage, full Softmax probability distribution, "
        "and execution latency. Average end-to-end inference latency is under 35 milliseconds."
    )
    add_body(
        "2) Interactive React 18 Dashboard: Built with React 18, Vite, TypeScript, and Tailwind CSS. The interface provides seven dedicated analytical views: "
        "Overview (KPI cards, architecture comparison), Dataset Explorer (class distribution, interactive sample browser), Model Architectures (layer sequence flowcharts), "
        "Performance Analytics (interactive training curves, confusion matrix heatmaps), Live Classification (drag-and-drop image upload, 1-click tile evaluation, "
        "real-time Softmax probability bars), Methodology (11-step pipeline), and Project Details. The interface uses a clean, light academic theme suited for university viva examination."
    )

    # SECTION VII: DISCUSSION AND LIMITATIONS
    add_heading_1("VII. DISCUSSION AND LIMITATIONS")
    add_body(
        "The empirical findings confirm that residual skip connections provide substantial representational advantages for remote sensing scene classification, "
        "even when trained strictly from scratch without transfer learning. ResNet-18 resolved severe feature confusions (e.g., Highway vs River, Residential vs Industrial) "
        "that hindered the baseline CNN, reducing test errors by nearly one-third."
    )
    add_body(
        "However, two scientific limitations should be noted: First, ResNet-18 possesses approximately 100 times more parameters (11.19M vs 111.9K) than the Baseline CNN. "
        "While residual connections facilitate optimization, the increased capacity also contributes to higher performance. A capacity-matched deep plain network would be required "
        "to completely isolate skip connections from capacity effects. Second, this study utilized only the 3 visible RGB bands. Sentinel-2 acquires 10 additional multispectral "
        "bands (e.g., Band 8 NIR, Band 11/12 SWIR, Bands 5-7 Vegetation Red-Edge), which carry diagnostic physical absorption properties for separating vegetated land covers."
    )

    # SECTION VIII: CONCLUSION AND FUTURE WORK
    add_heading_1("VIII. CONCLUSION AND FUTURE WORK")
    add_body(
        "This paper presented DeepSatVision, a controlled study evaluating deep learning architectures for Sentinel-2 satellite image classification on the EuroSAT benchmark. "
        "By comparing a custom 111.9K-parameter Baseline CNN against an 11.19M-parameter ResNet-18 trained from scratch under identical preprocessing and optimization budgets, "
        "we demonstrated that residual learning achieves 94.04% test accuracy (a +2.93 pp gain) and cuts classification errors by 32.9% on an independent 2,700-image test set. "
        "The complete pipeline was operationalized as a responsive full-stack platform providing real-time inference in under 35 milliseconds."
    )
    add_body(
        "Future research for the upcoming Major Project will focus on: (i) ingesting all 13 multispectral Sentinel-2 bands (EuroSATallBands) to resolve subtle vegetation confusions; "
        "(ii) transitioning from discrete patch classification to dense semantic segmentation using U-Net on large satellite swathes; (iii) investigating Vision Transformers (ViT) "
        "and foundation models; and (iv) incorporating Explainable AI (XAI) using Grad-CAM heatmaps to verify feature saliency."
    )

    # ACKNOWLEDGMENT
    add_heading_1("ACKNOWLEDGMENT")
    add_body(
        "The authors express their gratitude to their project supervisor, Dr. Aakanshi Gupta, Assistant Professor-III, Department of Computer Science and Engineering, "
        "Amity School of Engineering and Technology, Amity University Uttar Pradesh, Noida, for her guidance throughout this research. "
        "The authors also acknowledge Amity University for providing the computational infrastructure supporting this work.",
        indent=False
    )

    # REFERENCES
    add_heading_1("REFERENCES")
    refs = [
        "[1] P. Helber, B. Bischke, A. Dengel, and D. Borth, \"EuroSAT: A novel dataset and deep learning benchmark for land use and land cover classification,\" IEEE J. Sel. Topics Appl. Earth Observ. Remote Sens., vol. 12, no. 7, pp. 2217–2226, 2019, doi: 10.1109/JSTARS.2019.2918242.",
        "[2] K. He, X. Zhang, S. Ren, and J. Sun, \"Deep residual learning for image recognition,\" in Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR), 2016, pp. 770–778, doi: 10.1109/CVPR.2016.90.",
        "[3] R. Naushad, T. Kaur, and E. Ghaderpour, \"Deep transfer learning for land use and land cover classification: A comparative study,\" Sensors, vol. 21, no. 23, Art. no. 8083, 2021, doi: 10.3390/s21238083.",
        "[4] J. Jagannathan, M. Thanjai Vadivel, and C. Divya, \"Land use classification using multi-year Sentinel-2 images with deep learning ensemble network,\" Sci. Rep., vol. 15, Art. no. 29047, 2025, doi: 10.1038/s41598-025-12512-7.",
        "[5] K. Gundla, S. Martha, and A. K. Panigrahy, \"Toward explainable AI in satellite imagery: A ResNet-50-based study on EuroSAT classification,\" IEEE Access, vol. 13, pp. 165900–165908, 2025, doi: 10.1109/ACCESS.2025.3612014.",
        "[6] F. Çelik and K. Çelik, \"Optimizing land image classification: A deep learning approach with ResNet-101 on the EuroSAT dataset,\" Int. J. Eng. Geosci., vol. 10, no. 2, pp. 197–206, 2025, doi: 10.26833/ijeg.1538708.",
        "[7] H. Yassine, K. Tout, and M. Jaber, \"Improving LULC classification from satellite imagery using deep learning – EuroSAT dataset,\" Int. Arch. Photogramm. Remote Sens. Spatial Inf. Sci., vol. XLIII-B3-2021, pp. 369–376, 2021, doi: 10.5194/isprs-archives-XLIII-B3-2021-369-2021.",
        "[8] S. Kunwar and J. Ferdush, \"Mapping of land use and land cover (LULC) using EuroSAT and transfer learning,\" Revue Internationale de Géomatique, vol. 33, no. 1, pp. 1–13, 2024, doi: 10.32604/rig.2023.047627.",
        "[9] A. A. Adegun, S. Viriri, and J.-R. Tapamo, \"Review of deep learning methods for remote sensing satellite images classification: Experimental survey and comparative analysis,\" J. Big Data, vol. 10, Art. no. 93, 2023, doi: 10.1186/s40537-023-00772-x.",
        "[10] M. Khan, A. Hanan, M. Kenzhebay, M. Gazzea, and R. Arghandeh, \"Transformer-based land use and land cover classification with explainability using satellite imagery,\" Sci. Rep., vol. 14, Art. no. 16744, 2024, doi: 10.1038/s41598-024-67186-4.",
        "[11] P. Chachra, A. Tiwari, and M. Kumar, \"A deep CNN model for Landuse Landcover Classification for 4 Band Visible and NIR Datasets,\" ISPRS Ann. Photogramm. Remote Sens. Spatial Inf. Sci., vol. X-5/W2-2025, pp. 65–70, 2025, doi: 10.5194/isprs-annals-X-5-W2-2025-65-2025.",
        "[12] Advaith C. A., S. Agrawal, V. Kumar, S. Kumar, and P. S. Tiwari, \"Deep learning based land use land cover classification on multi-sensor remote sensing data,\" ISPRS Ann. Photogramm. Remote Sens. Spatial Inf. Sci., vol. X-5/W2-2025, pp. 7–14, 2025, doi: 10.5194/isprs-annals-X-5-W2-2025-7-2025.",
        "[13] A. F. Jocea, L. Porumb, L. Necula, and D. Raducanu, \"Sentinel-2 land cover classification: State-of-the-art methods and the reality of operational deployment—A systematic review,\" Sustainability, vol. 17, no. 22, Art. no. 10324, 2025, doi: 10.3390/su172210324.",
        "[14] M. Marzougui, G. A. Sampedro, A. Almadhor, S. Alsubai, A. Al Hejaili, and S. Abbas, \"Deep learning-based spatial pattern modeling for land use and land cover classification using satellite imagery,\" Meteorological Applications, vol. 32, no. 5, Art. no. e70064, 2025, doi: 10.1002/met.70064.",
        "[15] S. Salahuddin, N. Minallah, Z. Fayyaz, R. Zafar, S. H. A. Khan, and M. M. Khan, \"Comparative analysis of machine learning techniques on EuroSAT RGB for land use land cover classification,\" in Proc. 19th Int. Conf. Emerging Technologies (ICET), 2024, doi: 10.1109/ICET63392.2024.10935152.",
        "[16] M. J. Heidari, J. G. Borges, A. Najafi, and S. J. Alavi, \"A 3D convolutional neural network approach for monitoring land cover change using Sentinel-2 satellite imagery,\" Front. For. Glob. Change, vol. 8, Art. no. 1672747, 2026, doi: 10.3389/ffgc.2025.1672747.",
        "[17] \"Efficient 3D convolutional neural networks for Sentinel-2 land cover classification with limited ground truth data,\" Int. J. Digital Earth, 2025, doi: 10.1080/22797254.2025.2512531.",
        "[18] N. Kumar, N. Rajpal, and P. Soni, \"Classification of multispectral imagery using TL-ConvNeXt,\" Procedia Comput. Sci., vol. 283, pp. 2122–2131, 2026, doi: 10.1016/j.procs.2026.06.285.",
        "[19] A. Raut and S. Tomar, \"Optimizing land use and land cover classification with deep learning on multi-resolution datasets,\" Environ. Monit. Assess., vol. 198, no. 5, 2026, doi: 10.1007/s10661-026-15391-1.",
        "[20] P. Dwivedi, C. D. Chowdary, A. Hiremath, and J. Sairabanu, \"A comparative analysis of deep learning architectures for satellite image classification: Integrating performance, uncertainty, and optimization geometry,\" IEEE Geosci. Remote Sens. Lett., 2026, doi: 10.1109/LGRS.2026.3680631."
    ]

    for ref in refs:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.space_before = Pt(1)
        p_ref.paragraph_format.space_after = Pt(2)
        p_ref.paragraph_format.line_spacing = 1.02
        p_ref.paragraph_format.left_indent = Inches(0.2)
        p_ref.paragraph_format.first_line_indent = Inches(-0.2)
        r_ref = p_ref.add_run(ref)
        r_ref.font.name = "Times New Roman"
        r_ref.font.size = Pt(8)

    doc.save(out_path)
    print(f"[+] Successfully built updated research paper document: {out_path}")

if __name__ == "__main__":
    out_file = r"c:\PROJECTS\DeepSatVision\DeepSatVision_Research_Paper_Updated.docx"
    generate_updated_paper_docx(out_file)

