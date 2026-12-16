import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer(num_pages)
            super().showPage()
        super().save()

    def draw_header_footer(self, page_count):
        self.saveState()
        self.setFont("Times-Roman", 8)
        self.setFillColor(colors.HexColor("#475569"))
        
        # Header (pages > 1)
        if self._pageNumber > 1:
            self.drawString(54, 750, "DeepSatVision: AI-Based Land Use Classification from Sentinel-2 Images")
            self.drawRightString(612 - 54, 750, "IEEE Project Research Paper")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, 744, 612 - 54, 744)

        # Footer (all pages)
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(54, 45, 612 - 54, 45)
        self.drawString(54, 32, "Amity University Uttar Pradesh, Noida | B.Tech CSE (Data Science) Minor Project")
        self.drawRightString(612 - 54, 32, f"Page {self._pageNumber} of {page_count}")
        self.restoreState()

def build_pdf(out_path):
    # Standard margins: 0.75 in = 54 pt
    doc = SimpleDocTemplate(
        out_path,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()
    
    # Custom styles adhering to IEEE academic look
    title_style = ParagraphStyle(
        'PaperTitle',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=18,
        leading=22,
        alignment=1, # Center
        spaceAfter=12,
        textColor=colors.HexColor("#0F172A")
    )
    
    ieee_meta = ParagraphStyle(
        'IEEEMeta',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=8,
        leading=10,
        alignment=0,
        spaceAfter=8,
        textColor=colors.HexColor("#64748B")
    )

    author_name = ParagraphStyle(
        'AuthorName',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=10,
        leading=12,
        alignment=1,
        textColor=colors.HexColor("#0F172A")
    )

    author_affil = ParagraphStyle(
        'AuthorAffil',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=8,
        leading=10.5,
        alignment=1,
        textColor=colors.HexColor("#334155")
    )

    abs_style = ParagraphStyle(
        'AbstractBody',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=8.5,
        leading=11.5,
        alignment=4, # Justify
        spaceAfter=6,
        textColor=colors.HexColor("#1E293B")
    )

    h1_style = ParagraphStyle(
        'Heading1',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=10.5,
        leading=13,
        alignment=1, # Center for IEEE main headings
        spaceBefore=12,
        spaceAfter=5,
        textColor=colors.HexColor("#0F172A")
    )

    h2_style = ParagraphStyle(
        'Heading2',
        parent=styles['Normal'],
        fontName='Times-BoldItalic',
        fontSize=9.5,
        leading=12,
        alignment=0,
        spaceBefore=8,
        spaceAfter=3,
        textColor=colors.HexColor("#1E293B")
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=9,
        leading=12,
        alignment=4, # Justify
        spaceAfter=4,
        firstLineIndent=14,
        textColor=colors.HexColor("#1E293B")
    )

    tbl_caption = ParagraphStyle(
        'TableCaption',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=8,
        leading=10,
        alignment=1,
        spaceBefore=6,
        spaceAfter=3,
        textColor=colors.HexColor("#0F172A")
    )

    tbl_header = ParagraphStyle(
        'TblHeader',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=7.5,
        leading=9.5,
        alignment=1,
        textColor=colors.white
    )

    tbl_cell = ParagraphStyle(
        'TblCell',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=7.5,
        leading=9.5,
        alignment=1,
        textColor=colors.HexColor("#1E293B")
    )

    ref_style = ParagraphStyle(
        'RefStyle',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=7.5,
        leading=9.5,
        alignment=4,
        spaceAfter=2,
        leftIndent=14,
        firstLineIndent=-14,
        textColor=colors.HexColor("#334155")
    )

    story = []

    # Metadata & Title
    story.append(Paragraph("XXX-X-XXXX-XXXX-X/XX/$XX.00 ©20XX IEEE", ieee_meta))
    story.append(Paragraph("DeepSatVision: AI-Based Land Use Classification from Sentinel-2 Images", title_style))

    # Authors Table
    a1_p = [
        Paragraph("<b>Farhan Ahmed Siddique</b>", author_name),
        Paragraph("Dept. of Computer Science and Engineering (Data Science)<br/>Amity School of Engineering and Technology, Amity University<br/>Noida, India<br/>farhan.ahmed@amity.edu", author_affil)
    ]
    a2_p = [
        Paragraph("<b>Adesh Pal</b>", author_name),
        Paragraph("Dept. of Computer Science and Engineering (Data Science)<br/>Amity School of Engineering and Technology, Amity University<br/>Noida, India<br/>adesh.pal@amity.edu", author_affil)
    ]
    
    auth_table = Table([[a1_p, a2_p]], colWidths=[252, 252])
    auth_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(auth_table)
    story.append(Spacer(1, 4))

    # Abstract Box
    abs_text = (
        "<b><i>Abstract</i>—This paper presents a controlled experimental comparison between a custom baseline Convolutional Neural Network (CNN) "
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
        "web platform featuring an asynchronous FastAPI inference engine (&lt;35 ms latency) and an interactive React 18 dashboard for live validation.</b>"
    )
    story.append(Paragraph(abs_text, abs_style))

    kw_text = "<b><i>Keywords</i>—Land Use and Land Cover (LULC), EuroSAT, Sentinel-2, Convolutional Neural Network, ResNet-18, residual learning, from-scratch training, remote sensing, FastAPI, full-stack deployment</b>"
    story.append(Paragraph(kw_text, abs_style))
    story.append(Spacer(1, 4))

    # SECTION I
    story.append(Paragraph("I. INTRODUCTION", h1_style))
    story.append(Paragraph(
        "Automated interpretation of satellite imagery has become imperative as Earth-observation constellations such as the European Space Agency's (ESA) "
        "Sentinel-2 mission generate massive continuous data volumes. Land Use and Land Cover (LULC) classification assigns categorical semantic labels "
        "— such as forests, agricultural crops, waterways, or residential settlements — to terrestrial surface footprints. Precise LULC mapping serves critical societal "
        "functions in environmental monitoring, deforestation accounting, municipal urban planning, food security estimation, and disaster management. "
        "Traditional visual interpretation and manual surveys cannot scale to continental satellite archives, necessitating automated learning-based computer vision frameworks.",
        body_style
    ))
    story.append(Paragraph(
        "Convolutional Neural Networks (CNNs) have emerged as the standard methodology for image-based LULC classification due to their intrinsic capacity to learn "
        "hierarchical spatial representations directly from raw pixel tensors. However, a foundational research question remains: does a deep residual architecture "
        "provide measurable classification gains over a well-tuned compact CNN baseline when both are trained entirely from scratch under identical preprocessing, "
        "split partitions, and optimization regimes, without relying on transfer learning from natural image datasets such as ImageNet?",
        body_style
    ))
    story.append(Paragraph(
        "This study addresses that question directly using the EuroSAT benchmark. Two neural architectures were designed, trained, and benchmarked: a lightweight "
        "custom Baseline CNN and an 18-layer Residual Network (ResNet-18) implemented from scratch. Both models operate under an identical RGB data pipeline, "
        "stratified splits (18,900 train, 5,400 val, 2,700 test), Adam optimization, and 20-epoch budgets, providing a controlled comparison of their representational capabilities.",
        body_style
    ))
    story.append(Paragraph(
        "The core contributions of this paper are: (i) rigorous exploratory data analysis and extraction of global RGB channel statistics on EuroSAT; "
        "(ii) construction of a high-throughput, multi-threaded TensorFlow/Keras tf.data preprocessing pipeline; (iii) end-to-end implementation and training of a compact "
        "Baseline CNN (111.9K parameters); (iv) complete architectural synthesis and from-scratch training of ResNet-18 (11.19M parameters) using residual skip connections "
        "without ImageNet weights; (v) empirical benchmarking on an independent 2,700-image test set, demonstrating a +2.93 pp accuracy boost and a 32.9% error reduction; "
        "(vi) detailed class-wise confusion matrix and error pattern analysis across all 10 LULC categories; and (vii) engineering and deployment of an asynchronous "
        "FastAPI REST backend and React 18 dashboard enabling real-time (&lt;35 ms) satellite tile inference.",
        body_style
    ))

    # SECTION II
    story.append(Paragraph("II. RELATED WORK", h1_style))
    story.append(Paragraph(
        "Helber et al. [1] introduced the EuroSAT dataset as a benchmark for Sentinel-2 land-use and land-cover classification and established initial deep-learning baselines. "
        "He et al. [2] introduced residual learning through identity shortcut connections, resolving the vanishing gradient and degradation problems that historically prevented "
        "effective training of very deep convolutional networks. Naushad et al. [3] demonstrated the benefits of transfer learning on RGB EuroSAT using pretrained VGG16 and Wide Residual Networks. "
        "Jagannathan et al. [4] deployed an Inception-ResNetV2 and UNet ensemble for multi-year Sentinel-2 classification, while Gundla et al. [5] investigated ResNet-50 with explainability on EuroSAT. "
        "Çelik and Çelik [6] evaluated ResNet-101 with specialized feature-processing modules on EuroSAT. Yassine et al. [7] proved that Sentinel-2 spectral bands beyond RGB provide richer discriminant power. "
        "Kunwar and Ferdush [8] reported high accuracy from transfer-learned backbones on RGB EuroSAT. Adegun et al. [9] presented an extensive experimental survey of deep CNNs and vision transformers on remote sensing benchmarks, "
        "and Khan et al. [10] explored transformer-based LULC classification with Grad-CAM explainability.",
        body_style
    ))
    story.append(Paragraph(
        "Recent research continues to explore multispectral inputs, lightweight topologies, and hybrid models. Chachra et al. [11] introduced a lightweight 4-band RGB-NIR CNN on EuroSAT, "
        "while Advaith et al. [12] leveraged multi-sensor data with a SegFormer transformer architecture. Jocea et al. [13] systematically reviewed Sentinel-2 LULC literature, highlighting the operational gap "
        "between benchmark evaluation and real-world deployment. Marzougui et al. [14] applied Inception-V3 for spatial pattern modeling on EuroSAT. Salahuddin et al. [15] provided a comparative evaluation of "
        "classical machine learning techniques (SVM, Random Forest) on EuroSAT RGB. Heidari et al. [16] demonstrated 3D CNNs for land-cover change detection using Sentinel-2 temporal stacks, "
        "which was complemented by [17] studying 3D spatial-spectral convolutions under sparse supervision. Kumar et al. [18] evaluated transfer-learned ConvNeXt variants, while Raut and Tomar [19] "
        "compared multi-resolution deep architectures. Notably, Dwivedi et al. [20] presented a controlled study of ResNet-18 on EuroSAT, evaluating the interaction of architecture and spectral depth.",
        body_style
    ))
    story.append(Paragraph(
        "While prior works achieve high accuracy through transfer learning from ImageNet or expanded spectral bands, few systematically analyze whether residual skip connections provide genuine structural "
        "advantages when trained strictly from scratch on low-resolution (64×64) satellite patches. Natural images from ImageNet possess vastly different statistical, perspective, and scale properties than nadir satellite scenes. "
        "Our work addresses this empirical gap with a strictly controlled from-scratch benchmark paired with full-stack operational deployment.",
        body_style
    ))

    # SECTION III
    story.append(Paragraph("III. DATASET AND PREPROCESSING", h1_style))
    story.append(Paragraph("A. EuroSAT Dataset Specification", h2_style))
    story.append(Paragraph(
        "The EuroSAT benchmark [1] comprises 27,000 georeferenced image patches extracted from Sentinel-2 satellite acquisitions over 34 European countries. "
        "Each patch has a spatial dimension of 64×64 pixels across three optical spectral bands: Band 4 (Red, ~665 nm), Band 3 (Green, ~560 nm), and Band 2 (Blue, ~490 nm). "
        "With a Ground Sampling Distance (GSD) of 10 meters per pixel, every image encompasses a physical ground footprint of 640 m × 640 m (0.4096 km²).",
        body_style
    ))
    
    story.append(Paragraph("B. LULC Classes and Semantic Challenges", h2_style))
    story.append(Paragraph(
        "The dataset spans ten distinct categories: AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River, and SeaLake. "
        "These categories encompass both natural biophysical covers and anthropogenic structures. Certain class pairs exhibit high inter-class visual similarity: "
        "PermanentCrop (orchards, vineyards) often exhibits exposed soil and grass between tree rows, causing severe spectral overlap with AnnualCrop and HerbaceousVegetation. "
        "Similarly, narrow Rivers and asphalt Highways exhibit comparable linear spatial geometries when traversing complex terrain.",
        body_style
    ))

    story.append(Paragraph("C. Stratified Dataset Partitioning", h2_style))
    story.append(Paragraph(
        "To guarantee experimental reproducibility and prevent data leakage, the 27,000 patches were partitioned via stratified sampling using a fixed seed (SEED = 42). "
        "The dataset was split into: (i) Training set: 18,900 images (70.0%) utilized for gradient backpropagation; (ii) Validation set: 5,400 images (20.0%) "
        "used for learning rate scheduling, model checkpointing, and early stopping; and (iii) Test set: 2,700 images (10.0%) strictly sequestered for final unbiased evaluation.",
        body_style
    ))

    story.append(Paragraph("D. Exploratory Data Analysis & Standardization Pipeline", h2_style))
    story.append(Paragraph(
        "Prior to model training, exploratory analysis was conducted across all 27,000 images to verify data integrity and compute global per-channel RGB statistical vectors. "
        "Because atmospheric attenuation and ground reflectance create uneven spectral distributions, raw integer pixels [0, 255] were converted to float32 [0.0, 1.0] and "
        "standardized using channel-wise Z-score normalization: X_norm = (X - μ_c) / σ_c.",
        body_style
    ))

    # Table I
    t1_data = [
        [Paragraph("Spectral Channel", tbl_header), Paragraph("Mean (μ)", tbl_header), Paragraph("Standard Deviation (σ)", tbl_header)],
        [Paragraph("Red (Band 4, 665 nm)", tbl_cell), Paragraph("0.3484", tbl_cell), Paragraph("0.2102", tbl_cell)],
        [Paragraph("Green (Band 3, 560 nm)", tbl_cell), Paragraph("0.3824", tbl_cell), Paragraph("0.1413", tbl_cell)],
        [Paragraph("Blue (Band 2, 490 nm)", tbl_cell), Paragraph("0.4085", tbl_cell), Paragraph("0.1186", tbl_cell)],
    ]
    t1 = Table(t1_data, colWidths=[180, 160, 164])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E293B")),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
    ]))
    
    story.append(Paragraph("TABLE I. COMPUTED EUROSAT RGB NORMALIZATION CONSTANTS", tbl_caption))
    story.append(t1)
    story.append(Spacer(1, 4))

    story.append(Paragraph(
        "A multi-threaded tf.data.Dataset pipeline was implemented. Training data underwent stochastic spatial augmentations: horizontal flips (p=0.5), "
        "vertical flips (p=0.5), and random rotations up to ±18° (factor = 0.05, fill_mode = 'reflect'). Satellite imagery captured from nadir orientation possesses "
        "rotational symmetry, making full 2D geometric augmentation physically sound. To eliminate hardware I/O bottlenecks, parallel CPU mapping (AUTOTUNE) "
        "and memory prefetching were incorporated, ensuring full GPU/CPU execution overlap.",
        body_style
    ))

    # SECTION IV
    story.append(Paragraph("IV. METHODOLOGY & MODEL ARCHITECTURES", h1_style))
    story.append(Paragraph("A. Custom Baseline CNN Architecture", h2_style))
    story.append(Paragraph(
        "The Baseline CNN is a compact sequential architecture comprising three convolutional blocks followed by a dense classification head. "
        "Block 1 contains 32 filters (3×3), Block 2 contains 64 filters (3×3), and Block 3 contains 128 filters (3×3), all using stride 1 and 'same' padding. "
        "Each convolution is immediately succeeded by Batch Normalization, Rectified Linear Unit (ReLU) activation, and MaxPooling2D (2×2, stride 2), "
        "downsampling the feature maps from 64×64 → 32×32 → 16×16 → 8×8. The classifier head applies GlobalAveragePooling2D, reducing the 8×8×128 tensor "
        "to a 128-dimensional feature vector, followed by a Dense layer with 128 units (ReLU), Dropout (rate = 0.30) for regularization, and a 10-unit Dense "
        "output layer with Softmax activation. The Baseline CNN comprises exactly 111,946 parameters (111,498 trainable, 448 non-trainable Batch Normalization parameters).",
        body_style
    ))

    story.append(Paragraph("B. ResNet-18 Implementation (From Scratch)", h2_style))
    story.append(Paragraph(
        "ResNet-18 [2] incorporates residual learning by reformulating stacked layers to fit a residual mapping F(x) = H(x) - x, producing the final block output "
        "H(x) = F(x) + x. This identity shortcut bypasses intermediate transformations, providing an unimpeded gradient highway during backpropagation: "
        "∂L/∂x = (∂L/∂H)(∂F/∂x + 1), which prevents gradient decay across deep layers.",
        body_style
    ))
    story.append(Paragraph(
        "The implemented ResNet-18 was constructed entirely from scratch using the Keras Functional API. The network begins with a stem stage: Conv2D (64 filters, 7×7, stride 2, same padding), "
        "followed by Batch Normalization, ReLU, and MaxPooling2D (3×3, stride 2), producing an initial 16×16×64 representation. This is followed by four residual stages, "
        "each housing two BasicBlocks (each block containing two 3×3 convolutions with Batch Normalization and ReLU):<br/>"
        "• Stage 1: Two BasicBlocks with 64 filters (stride 1). Dimensions remain 16×16×64 using identity shortcuts.<br/>"
        "• Stage 2: Two BasicBlocks with 128 filters. Block 1 downsamples via stride 2 to 8×8×128, utilizing a 1×1 projection shortcut (Conv2D with 128 filters, stride 2, BatchNorm) "
        "to match tensor dimensions for element-wise addition.<br/>"
        "• Stage 3: Two BasicBlocks with 256 filters. Block 1 downsamples via stride 2 to 4×4×256 with a 1×1 projection shortcut.<br/>"
        "• Stage 4: Two BasicBlocks with 512 filters. Block 1 downsamples via stride 2 to 2×2×512 with a 1×1 projection shortcut.",
        body_style
    ))
    story.append(Paragraph(
        "The model terminates in a GlobalAveragePooling2D layer collapsing the 2×2×512 feature maps into a 512-dimensional vector, feeding directly into a 10-unit Softmax classifier. "
        "The architecture totals 11,191,242 parameters (11,181,642 trainable, 9,600 non-trainable). Crucially, no ImageNet weights were used; all weights were randomly initialized.",
        body_style
    ))

    story.append(Paragraph("C. Training Protocol and Hyperparameters", h2_style))
    story.append(Paragraph(
        "Both models were trained using identical hyperparameter configurations: Adam optimizer (initial learning rate = 0.001, β₁ = 0.9, β₂ = 0.999), "
        "Sparse Categorical Cross-Entropy loss, mini-batch size of 32 (591 steps per epoch), and a maximum budget of 20 epochs. "
        "Three callbacks governed training: (i) ModelCheckpoint monitoring validation loss to serialize only optimal weights; "
        "(ii) ReduceLROnPlateau (factor = 0.2, patience = 3, min_lr = 1e-6) to drop the learning rate when loss plateaus; and "
        "(iii) EarlyStopping (patience = 5) with best weight restoration.",
        body_style
    ))

    # SECTION V
    story.append(Paragraph("V. EXPERIMENTAL RESULTS AND BENCHMARKING", h1_style))
    story.append(Paragraph("A. Overall Test-Set Benchmark Comparison", h2_style))
    story.append(Paragraph(
        "Following training, both optimal checkpoints were evaluated on the held-out test partition of 2,700 images. "
        "Table II summarizes the primary quantitative metrics.",
        body_style
    ))

    # Table II
    t2_data = [
        [Paragraph("Model Architecture", tbl_header), Paragraph("Test Acc.", tbl_header), Paragraph("Test Loss", tbl_header), Paragraph("Macro Prec.", tbl_header), Paragraph("Macro Rec.", tbl_header), Paragraph("Macro F1", tbl_header), Paragraph("Misclass.", tbl_header)],
        [Paragraph("Baseline CNN (Scratch)", tbl_cell), Paragraph("91.11%", tbl_cell), Paragraph("0.2627", tbl_cell), Paragraph("91.53%", tbl_cell), Paragraph("90.86%", tbl_cell), Paragraph("90.92%", tbl_cell), Paragraph("240 / 2700", tbl_cell)],
        [Paragraph("ResNet-18 (Scratch)", tbl_cell), Paragraph("94.04%", tbl_cell), Paragraph("0.1737", tbl_cell), Paragraph("93.89%", tbl_cell), Paragraph("94.00%", tbl_cell), Paragraph("93.92%", tbl_cell), Paragraph("161 / 2700", tbl_cell)],
    ]
    t2 = Table(t2_data, colWidths=[114, 60, 60, 65, 65, 65, 75])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
    ]))
    story.append(Paragraph("TABLE II. COMPREHENSIVE BENCHMARK RESULTS ON HELD-OUT TEST DATASET (2,700 SAMPLES)", tbl_caption))
    story.append(t2)
    story.append(Spacer(1, 4))

    story.append(Paragraph(
        "ResNet-18 outperformed the Baseline CNN across all metrics, achieving a +2.93 percentage point gain in test accuracy (94.04% vs 91.11%) "
        "and a 33.9% reduction in test loss (0.1737 vs 0.2627). In absolute terms, ResNet-18 reduced misclassified test images from 240 down to 161, "
        "representing a 32.9% reduction in total classification error (79 fewer errors). The lower test loss indicates substantially improved probability calibration "
        "and reduced overconfidence on ambiguous boundary scenes.",
        body_style
    ))

    story.append(Paragraph("B. Class-Wise Performance Analysis", h2_style))
    story.append(Paragraph(
        "Table III details the per-class precision, recall, and F1-score breakdown for ResNet-18 on the independent test set.",
        body_style
    ))

    # Table III
    t3_data = [
        [Paragraph("LULC Category", tbl_header), Paragraph("Precision", tbl_header), Paragraph("Recall", tbl_header), Paragraph("F1-Score", tbl_header), Paragraph("Test Support", tbl_header)],
        [Paragraph("AnnualCrop", tbl_cell), Paragraph("95.53%", tbl_cell), Paragraph("92.67%", tbl_cell), Paragraph("94.08%", tbl_cell), Paragraph("300", tbl_cell)],
        [Paragraph("Forest", tbl_cell), Paragraph("98.25%", tbl_cell), Paragraph("93.67%", tbl_cell), Paragraph("95.90%", tbl_cell), Paragraph("300", tbl_cell)],
        [Paragraph("HerbaceousVegetation", tbl_cell), Paragraph("92.23%", tbl_cell), Paragraph("91.00%", tbl_cell), Paragraph("91.61%", tbl_cell), Paragraph("300", tbl_cell)],
        [Paragraph("Highway", tbl_cell), Paragraph("91.60%", tbl_cell), Paragraph("96.00%", tbl_cell), Paragraph("93.75%", tbl_cell), Paragraph("250", tbl_cell)],
        [Paragraph("Industrial", tbl_cell), Paragraph("95.14%", tbl_cell), Paragraph("94.00%", tbl_cell), Paragraph("94.57%", tbl_cell), Paragraph("250", tbl_cell)],
        [Paragraph("Pasture", tbl_cell), Paragraph("90.95%", tbl_cell), Paragraph("95.50%", tbl_cell), Paragraph("93.17%", tbl_cell), Paragraph("200", tbl_cell)],
        [Paragraph("PermanentCrop", tbl_cell), Paragraph("89.56%", tbl_cell), Paragraph("89.20%", tbl_cell), Paragraph("89.38%", tbl_cell), Paragraph("250", tbl_cell)],
        [Paragraph("Residential", tbl_cell), Paragraph("93.02%", tbl_cell), Paragraph("97.67%", tbl_cell), Paragraph("95.28%", tbl_cell), Paragraph("300", tbl_cell)],
        [Paragraph("River", tbl_cell), Paragraph("94.26%", tbl_cell), Paragraph("92.00%", tbl_cell), Paragraph("93.12%", tbl_cell), Paragraph("250", tbl_cell)],
        [Paragraph("SeaLake", tbl_cell), Paragraph("98.33%", tbl_cell), Paragraph("98.33%", tbl_cell), Paragraph("98.33%", tbl_cell), Paragraph("300", tbl_cell)],
    ]
    t3 = Table(t3_data, colWidths=[140, 90, 90, 94, 90])
    t3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E293B")),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
    ]))
    story.append(Paragraph("TABLE III. PER-CLASS CLASSIFICATION REPORT FOR RESNET-18 (TEST SPLIT, N=2,700)", tbl_caption))
    story.append(t3)
    story.append(Spacer(1, 4))

    story.append(Paragraph(
        "Analysis of Table III and the confusion matrices highlights key physical phenomena: "
        "(i) SeaLake achieved the highest performance (98.33% F1-score), owing to deep water bodies absorbing near-infrared and visible red radiation, "
        "creating distinct low-reflectance signatures; (ii) Forest achieved 98.25% precision and 95.90% F1, demonstrating robust canopy texture discrimination; "
        "(iii) Highway and Residential achieved exceptional recall (96.00% and 97.67% respectively), proving ResNet-18 effectively captured linear corridors "
        "and high spatial-frequency roof tiles; (iv) PermanentCrop was the most challenging category, exhibiting the lowest recall (89.20%) and lowest F1 (89.38%). "
        "Visual inspection confirms that young orchards and vineyards expose underlying soil and grasses between orderly rows, inducing systematic confusion with "
        "HerbaceousVegetation and AnnualCrop at 10-meter ground resolution.",
        body_style
    ))

    # SECTION VI
    story.append(Paragraph("VI. SYSTEM ARCHITECTURE & FULL-STACK DEPLOYMENT", h1_style))
    story.append(Paragraph(
        "To bridge the gap between offline model evaluation and practical utility, DeepSatVision was integrated into a production-ready, full-stack demonstration platform. "
        "The system architecture comprises two decoupled layers:<br/>"
        "<b>1) Asynchronous FastAPI REST Backend:</b> Implemented in Python using FastAPI and Uvicorn. To eliminate inference delays, an asynchronous lifespan handler "
        "preloads both trained Keras checkpoints (models/best_baseline_cnn.keras and models/best_resnet18.keras) into server memory at initialization. "
        "The primary prediction endpoint (/api/predict) accepts multipart image payloads or local tile references, validates tensor formats, executes PIL decoding, "
        "applies identical Z-score normalization, executes the forward pass, and returns the top predicted class, confidence percentage, full Softmax probability distribution, "
        "and execution latency. Average end-to-end inference latency is under 35 milliseconds.<br/>"
        "<b>2) Interactive React 18 Dashboard:</b> Built with React 18, Vite, TypeScript, and Tailwind CSS. The interface provides seven dedicated analytical views: "
        "Overview (KPI cards, architecture comparison), Dataset Explorer (class distribution, interactive sample browser), Model Architectures (layer sequence flowcharts), "
        "Performance Analytics (interactive training curves, confusion matrix heatmaps), Live Classification (drag-and-drop image upload, 1-click tile evaluation, "
        "real-time Softmax probability bars), Methodology (11-step pipeline), and Project Details. The interface uses a clean, light academic theme suited for university viva examination.",
        body_style
    ))

    # SECTION VII
    story.append(Paragraph("VII. DISCUSSION AND LIMITATIONS", h1_style))
    story.append(Paragraph(
        "The empirical findings confirm that residual skip connections provide substantial representational advantages for remote sensing scene classification, "
        "even when trained strictly from scratch without transfer learning. ResNet-18 resolved severe feature confusions (e.g., Highway vs River, Residential vs Industrial) "
        "that hindered the baseline CNN, reducing test errors by nearly one-third.",
        body_style
    ))
    story.append(Paragraph(
        "However, two scientific limitations should be noted: First, ResNet-18 possesses approximately 100 times more parameters (11.19M vs 111.9K) than the Baseline CNN. "
        "While residual connections facilitate optimization, the increased capacity also contributes to higher performance. A capacity-matched deep plain network would be required "
        "to completely isolate skip connections from capacity effects. Second, this study utilized only the 3 visible RGB bands. Sentinel-2 acquires 10 additional multispectral "
        "bands (e.g., Band 8 NIR, Band 11/12 SWIR, Bands 5-7 Vegetation Red-Edge), which carry diagnostic physical absorption properties for separating vegetated land covers.",
        body_style
    ))

    # SECTION VIII
    story.append(Paragraph("VIII. CONCLUSION AND FUTURE WORK", h1_style))
    story.append(Paragraph(
        "This paper presented DeepSatVision, a controlled study evaluating deep learning architectures for Sentinel-2 satellite image classification on the EuroSAT benchmark. "
        "By comparing a custom 111.9K-parameter Baseline CNN against an 11.19M-parameter ResNet-18 trained from scratch under identical preprocessing and optimization budgets, "
        "we demonstrated that residual learning achieves 94.04% test accuracy (a +2.93 pp gain) and cuts classification errors by 32.9% on an independent 2,700-image test set. "
        "The complete pipeline was operationalized as a responsive full-stack platform providing real-time inference in under 35 milliseconds.",
        body_style
    ))
    story.append(Paragraph(
        "Future research for the upcoming Major Project will focus on: (i) ingesting all 13 multispectral Sentinel-2 bands (EuroSATallBands) to resolve subtle vegetation confusions; "
        "(ii) transitioning from discrete patch classification to dense semantic segmentation using U-Net on large satellite swathes; (iii) investigating Vision Transformers (ViT) "
        "and foundation models; and (iv) incorporating Explainable AI (XAI) using Grad-CAM heatmaps to verify feature saliency.",
        body_style
    ))

    # ACKNOWLEDGMENT
    story.append(Paragraph("ACKNOWLEDGMENT", h1_style))
    story.append(Paragraph(
        "The authors express their gratitude to their project supervisor, Dr. Aakanshi Gupta, Assistant Professor-III, Department of Computer Science and Engineering, "
        "Amity School of Engineering and Technology, Amity University Uttar Pradesh, Noida, for her guidance throughout this research. "
        "The authors also acknowledge Amity University for providing the computational infrastructure supporting this work.",
        body_style
    ))

    # REFERENCES
    story.append(Paragraph("REFERENCES", h1_style))
    refs = [
        "[1] P. Helber, B. Bischke, A. Dengel, and D. Borth, \"EuroSAT: A novel dataset and deep learning benchmark for land use and land cover classification,\" <i>IEEE J. Sel. Topics Appl. Earth Observ. Remote Sens.</i>, vol. 12, no. 7, pp. 2217–2226, 2019.",
        "[2] K. He, X. Zhang, S. Ren, and J. Sun, \"Deep residual learning for image recognition,\" in <i>Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR)</i>, 2016, pp. 770–778.",
        "[3] R. Naushad, T. Kaur, and E. Ghaderpour, \"Deep transfer learning for land use and land cover classification: A comparative study,\" <i>Sensors</i>, vol. 21, no. 23, Art. no. 8083, 2021.",
        "[4] J. Jagannathan, M. Thanjai Vadivel, and C. Divya, \"Land use classification using multi-year Sentinel-2 images with deep learning ensemble network,\" <i>Sci. Rep.</i>, vol. 15, Art. no. 29047, 2025.",
        "[5] K. Gundla, S. Martha, and A. K. Panigrahy, \"Toward explainable AI in satellite imagery: A ResNet-50-based study on EuroSAT classification,\" <i>IEEE Access</i>, vol. 13, pp. 165900–165908, 2025.",
        "[6] F. Çelik and K. Çelik, \"Optimizing land image classification: A deep learning approach with ResNet-101 on the EuroSAT dataset,\" <i>Int. J. Eng. Geosci.</i>, vol. 10, no. 2, pp. 197–206, 2025.",
        "[7] H. Yassine, K. Tout, and M. Jaber, \"Improving LULC classification from satellite imagery using deep learning – EuroSAT dataset,\" <i>Int. Arch. Photogramm. Remote Sens. Spatial Inf. Sci.</i>, vol. XLIII-B3-2021, pp. 369–376, 2021.",
        "[8] S. Kunwar and J. Ferdush, \"Mapping of land use and land cover (LULC) using EuroSAT and transfer learning,\" <i>Revue Internationale de Géomatique</i>, vol. 33, no. 1, pp. 1–13, 2024.",
        "[9] A. A. Adegun, S. Viriri, and J.-R. Tapamo, \"Review of deep learning methods for remote sensing satellite images classification: Experimental survey and comparative analysis,\" <i>J. Big Data</i>, vol. 10, Art. no. 93, 2023.",
        "[10] M. Khan, A. Hanan, M. Kenzhebay, M. Gazzea, and R. Arghandeh, \"Transformer-based land use and land cover classification with explainability using satellite imagery,\" <i>Sci. Rep.</i>, vol. 14, Art. no. 16744, 2024.",
        "[11] P. Chachra, A. Tiwari, and M. Kumar, \"A deep CNN model for Landuse Landcover Classification for 4 Band Visible and NIR Datasets,\" <i>ISPRS Ann. Photogramm. Remote Sens. Spatial Inf. Sci.</i>, vol. X-5/W2-2025, pp. 65–70, 2025.",
        "[12] Advaith C. A., S. Agrawal, V. Kumar, S. Kumar, and P. S. Tiwari, \"Deep learning based land use land cover classification on multi-sensor remote sensing data,\" <i>ISPRS Ann. Photogramm. Remote Sens. Spatial Inf. Sci.</i>, vol. X-5/W2-2025, pp. 7–14, 2025.",
        "[13] A. F. Jocea, L. Porumb, L. Necula, and D. Raducanu, \"Sentinel-2 land cover classification: State-of-the-art methods and the reality of operational deployment—A systematic review,\" <i>Sustainability</i>, vol. 17, no. 22, Art. no. 10324, 2025.",
        "[14] M. Marzougui, G. A. Sampedro, A. Almadhor, S. Alsubai, A. Al Hejaili, and S. Abbas, \"Deep learning-based spatial pattern modeling for land use and land cover classification using satellite imagery,\" <i>Meteorological Applications</i>, vol. 32, no. 5, Art. no. e70064, 2025.",
        "[15] S. Salahuddin, N. Minallah, Z. Fayyaz, R. Zafar, S. H. A. Khan, and M. M. Khan, \"Comparative analysis of machine learning techniques on EuroSAT RGB for land use land cover classification,\" in <i>Proc. 19th Int. Conf. Emerging Technologies (ICET)</i>, 2024.",
        "[16] M. J. Heidari, J. G. Borges, A. Najafi, and S. J. Alavi, \"A 3D convolutional neural network approach for monitoring land cover change using Sentinel-2 satellite imagery,\" <i>Front. For. Glob. Change</i>, vol. 8, Art. no. 1672747, 2026.",
        "[17] \"Efficient 3D convolutional neural networks for Sentinel-2 land cover classification with limited ground truth data,\" <i>Int. J. Digital Earth</i>, 2025.",
        "[18] N. Kumar, N. Rajpal, and P. Soni, \"Classification of multispectral imagery using TL-ConvNeXt,\" <i>Procedia Comput. Sci.</i>, vol. 283, pp. 2122–2131, 2026.",
        "[19] A. Raut and S. Tomar, \"Optimizing land use and land cover classification with deep learning on multi-resolution datasets,\" <i>Environ. Monit. Assess.</i>, vol. 198, no. 5, 2026.",
        "[20] P. Dwivedi, C. D. Chowdary, A. Hiremath, and J. Sairabanu, \"A comparative analysis of deep learning architectures for satellite image classification: Integrating performance, uncertainty, and optimization geometry,\" <i>IEEE Geosci. Remote Sens. Lett.</i>, 2026."
    ]

    for ref in refs:
        story.append(Paragraph(ref, ref_style))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"[+] Successfully compiled PDF to: {out_path}")

if __name__ == "__main__":
    out_pdf = r"c:\PROJECTS\DeepSatVision\DeepSatVision_Research_Paper_Updated.pdf"
    build_pdf(out_pdf)

