# -*- coding: utf-8 -*-
"""All report prose for the PV fault-detection MSc report.

Every number here is taken from the executed submission notebook
(PV_Fault_Detection_CNN_vs_ViT_p_6_8.ipynb) and must not be edited without
re-checking it against that notebook's baked-in outputs.

Conventions consumed by build_report.py:
  "3.1 Some Title"        -> Heading 2
  [[FIG:name.png|caption]] -> centred image + numbered caption
  [[TAB:key|caption]]      -> table built from TABLES[key], caption above
"""

# --------------------------------------------------------------------------
# Tables. First row is the header row.
# --------------------------------------------------------------------------
TABLES = {
    'class_dist': [
        ['Class', 'Images', 'Share of dataset (%)', 'Fault character'],
        ['No-Anomaly', '10,000', '50.0', 'Healthy module'],
        ['Cell', '1,877', '9.4', 'Single overheating cell'],
        ['Vegetation', '1,639', '8.2', 'Shading from plant growth'],
        ['Diode', '1,499', '7.5', 'Bypass diode activated'],
        ['Cell-Multi', '1,288', '6.4', 'Several overheating cells'],
        ['Shadowing', '1,056', '5.3', 'Shading from structures'],
        ['Cracking', '940', '4.7', 'Cracked cell surface'],
        ['Offline-Module', '827', '4.1', 'Whole module inactive'],
        ['Hot-Spot', '249', '1.2', 'Localised hot region'],
        ['Hot-Spot-Multi', '246', '1.2', 'Several hot regions'],
        ['Soiling', '204', '1.0', 'Dirt or debris on glass'],
        ['Diode-Multi', '175', '0.9', 'Several diodes activated'],
    ],
    'split': [
        ['Subset', 'Images', 'Share (%)', 'Purpose'],
        ['Training', '14,000', '70', 'Weight updates'],
        ['Validation', '3,000', '15', 'Early stopping and model selection'],
        ['Test', '3,000', '15', 'Final reporting only, used once'],
    ],
    'hyper': [
        ['Setting', 'Value', 'Applied to'],
        ['Optimiser', 'AdamW', 'Both models'],
        ['Learning rate', '3e-4 (CNN), 1e-4 (ViT)', 'Both models'],
        ['Weight decay', '1e-4', 'Both models'],
        ['LR schedule', 'Cosine annealing', 'Both models'],
        ['Batch size', '64', 'Both models'],
        ['Maximum epochs', '15', 'Both models'],
        ['Early stopping patience', '4 epochs on validation macro-F1', 'Both models'],
        ['Input resolution', '224 x 224 (upsampled from 24 x 40)', 'Both models'],
        ['Loss', 'Cross-entropy with inverse-frequency class weights', 'Both models'],
        ['Sampler', 'WeightedRandomSampler', 'Training loader only'],
        ['Random seed', '42', 'Python, NumPy and PyTorch'],
    ],
    'headline': [
        ['Model', 'Test accuracy', 'Macro-F1', 'Trainable parameters', 'Inference (ms/image)'],
        ['ResNet-18 (CNN)', '0.611', '0.578', '11.2 M', '4.72'],
        ['ViT-Small', '0.575', '0.537', '21.7 M', '10.23'],
        ['Majority-class baseline', '0.500', '0.056', 'n/a', 'n/a'],
    ],
    'perclass': [
        ['Class', 'CNN precision', 'CNN recall', 'CNN F1', 'ViT precision', 'ViT recall', 'ViT F1', 'Support'],
        ['Cell', '0.52', '0.63', '0.57', '0.62', '0.62', '0.62', '281'],
        ['Cell-Multi', '0.49', '0.49', '0.49', '0.43', '0.49', '0.46', '193'],
        ['Cracking', '0.68', '0.71', '0.69', '0.58', '0.79', '0.67', '141'],
        ['Diode', '0.84', '0.96', '0.90', '0.75', '0.97', '0.85', '225'],
        ['Diode-Multi', '0.81', '0.96', '0.88', '0.86', '0.92', '0.89', '26'],
        ['Hot-Spot', '0.34', '0.65', '0.45', '0.16', '0.65', '0.26', '37'],
        ['Hot-Spot-Multi', '0.28', '0.49', '0.36', '0.29', '0.41', '0.34', '37'],
        ['No-Anomaly', '0.98', '0.50', '0.66', '0.97', '0.45', '0.62', '1500'],
        ['Offline-Module', '0.24', '0.78', '0.37', '0.23', '0.78', '0.35', '124'],
        ['Shadowing', '0.39', '0.89', '0.54', '0.36', '0.85', '0.50', '159'],
        ['Soiling', '0.41', '0.42', '0.41', '0.24', '0.39', '0.30', '31'],
        ['Vegetation', '0.54', '0.74', '0.62', '0.61', '0.58', '0.59', '246'],
        ['Macro average', '0.54', '0.68', '0.58', '0.51', '0.66', '0.54', '3000'],
        ['Weighted average', '0.76', '0.61', '0.63', '0.75', '0.57', '0.60', '3000'],
    ],
    'binary': [
        ['Metric', 'ResNet-18', 'ViT-Small'],
        ['Accuracy', '0.743', '0.719'],
        ['Fault precision', '0.663', '0.643'],
        ['Fault recall', '0.988', '0.987'],
        ['Fault F1', '0.794', '0.778'],
        ['Missed faults (false negatives)', '18', '19'],
        ['False alarms (false positives)', '753', '824'],
    ],
    'mcnemar': [
        ['Outcome on the same test image', 'Count'],
        ['Both models correct', '1,395'],
        ['CNN correct, ViT wrong', '438'],
        ['ViT correct, CNN wrong', '330'],
        ['Both models wrong', '837'],
        ["McNemar's chi-squared", '14.91'],
        ['p-value', '0.0001'],
    ],
    'env': [
        ['Component', 'Version'],
        ['Python', '3.12.13 (Linux 6.6.122)'],
        ['PyTorch', '2.11.0+cu128'],
        ['timm', '1.0.28'],
        ['scikit-learn', '1.6.1'],
        ['NumPy', '2.0.2'],
        ['pandas', '2.2.2'],
        ['Accelerator', 'NVIDIA Tesla T4 GPU'],
        ['Random seed', '42'],
    ],
    'related': [
        ['Study', 'Data', 'Task', 'Reported performance'],
        ['Akram et al. [6]', 'Private IR imagery', 'Binary defect detection', '~99% accuracy, 2 classes'],
        ['Kellil et al. [7]', 'Field IR, Algerian climate', '4-6 fault classes', '~92-98% accuracy'],
        ['Millendorf et al. [1]', 'InfraredSolarModules, 24 x 40 px', '12-class classification', '~62% accuracy (ResNet-50)'],
        ['This project', 'InfraredSolarModules, 24 x 40 px', '12-class classification', '61.1% accuracy, 0.578 macro-F1'],
        ['This project', 'InfraredSolarModules, 24 x 40 px', 'Binary detection', '74.3% accuracy, 98.8% recall'],
    ],
}

# --------------------------------------------------------------------------
# Front matter
# --------------------------------------------------------------------------
ABSTRACT = [
    "Infrared thermography is a fast, non-contact method of inspecting photovoltaic (PV) "
    "installations, but manually reviewing the thousands of thermal images produced by a single "
    "aerial survey is slow, costly and inconsistent between inspectors. This project investigates "
    "whether deep learning can automate fine-grained fault classification of PV modules, and "
    "specifically whether the global self-attention of a Vision Transformer offers any advantage "
    "over a conventional convolutional neural network on this task.",

    "The public InfraredSolarModules dataset was used, comprising 20,000 infrared images across "
    "twelve classes: eleven anomaly types plus a healthy No-Anomaly class. Two ImageNet-pretrained "
    "models, ResNet-18 and ViT-Small, were fine-tuned under identical conditions on a stratified "
    "70/15/15 split, using weighted random sampling and a class-weighted loss to counter a 57:1 "
    "imbalance ratio between the largest and smallest classes. Performance was assessed on a "
    "held-out test set of 3,000 images using macro-F1 as the headline metric, supported by a "
    "majority-class baseline, a binary fault-detection reframing, McNemar's paired significance "
    "test and Grad-CAM explainability.",

    "The convolutional baseline outperformed the transformer, reaching 61.1% accuracy and 0.578 "
    "macro-F1 against 57.5% and 0.537, while using roughly half the parameters and running about "
    "twice as fast at inference. McNemar's test returned p = 0.0001, indicating the difference is "
    "statistically significant rather than sampling noise, although it derives from a single "
    "training seed. Collapsing the problem to binary healthy-versus-faulty detection produced "
    "markedly stronger results, 74.3% accuracy at 98.8% fault recall, showing that the difficulty "
    "lies in distinguishing between fault types rather than in detecting that a fault is present. "
    "Grad-CAM overlays confirmed that both models base well-localised predictions on the correct "
    "thermal regions rather than on background artefacts.",

    "The central outcome is therefore a negative result for the Vision Transformer hypothesis on "
    "this dataset. The most plausible explanation is the imagery's very low native resolution of "
    "24 x 40 pixels, which leaves self-attention little genuine spatial detail to exploit and "
    "favours the stronger local inductive bias of the convolutional architecture. The work "
    "contributes a controlled, statistically tested architectural comparison on a public benchmark, "
    "an honest account of where such systems currently fail, and a set of clearly scoped "
    "recommendations for future multi-modal work.",

    "Keywords: photovoltaic fault detection; infrared thermography; convolutional neural networks; "
    "vision transformers; transfer learning; explainable AI; Grad-CAM; class imbalance.",
]

ACKNOWLEDGEMENTS = [
    "The author would like to thank the project supervisor for their guidance and feedback "
    "throughout this work, and the academic staff of the MSc Data Science programme for the "
    "teaching that made it possible.",

    "Thanks are also due to RaptorMaps and to Millendorf, Obropta and Vadhavkar for releasing the "
    "InfraredSolarModules dataset publicly, without which an investigation of this kind would not "
    "have been feasible within the timescale of a Master's project.",

    "Finally, the author thanks family and friends for their patience and encouragement during the "
    "preparation of this report.",
]

# --------------------------------------------------------------------------
# Chapter 1 - Introduction
# --------------------------------------------------------------------------
CH1_INTRO = [
    "Solar photovoltaic generation is now among the fastest-growing sources of electricity "
    "worldwide, and utility-scale installations routinely contain hundreds of thousands of "
    "individual modules. Every one of those modules degrades. Cells crack, bypass diodes activate, "
    "junction boxes fail, vegetation grows into the array and dust accumulates on the glass. Each "
    "of these conditions reduces yield, and some of them, particularly sustained hot spots, "
    "present a genuine fire risk. Because a photovoltaic plant produces no obvious signal when a "
    "single module underperforms, faults are frequently discovered only when they have already "
    "cost a measurable amount of generation.",

    "Infrared thermography has become the standard field technique for locating these faults. A "
    "faulty module dissipates energy as heat rather than exporting it, so most common failure "
    "modes leave a characteristic thermal signature that is invisible in the visible spectrum. "
    "Mounting a thermal camera on an unmanned aerial vehicle allows an entire site to be surveyed "
    "in hours rather than weeks. The bottleneck has consequently moved from data acquisition to "
    "data interpretation: a single survey can generate tens of thousands of thermal images, and "
    "these are still commonly triaged by a human inspector.",

    "This project addresses that interpretation bottleneck by treating fault diagnosis as an image "
    "classification problem and comparing two families of deep learning architecture on it. The "
    "work is deliberately framed as a controlled comparison rather than as an attempt to maximise "
    "a single accuracy figure, because the question of which architectural family suits "
    "low-resolution thermal imagery has direct practical consequences for anyone deploying such a "
    "system on edge hardware.",
]

CH1_PROBLEM = [
    "The problem addressed by this project is the manual interpretation of infrared thermographic "
    "imagery of photovoltaic modules. Following an aerial survey, an inspector must examine each "
    "thermal frame, decide whether the module it depicts is healthy, and if not, assign the "
    "anomaly to a fault category so that the correct maintenance action can be scheduled. "
    "Replacing a module, resetting an inverter, clearing vegetation and cleaning soiling are very "
    "different interventions with very different costs, so a simple healthy-or-faulty verdict is "
    "of limited operational value on its own.",

    "Those affected are plant operators and operations-and-maintenance contractors, who carry the "
    "cost of inspection and of any generation lost to undetected faults, and ultimately the "
    "consumers and investors who bear that cost. Inspectors themselves are affected by the "
    "monotony of the task, which is a known source of attentional error when the great majority "
    "of images show nothing wrong.",

    "The problem occurs at every operational solar site and recurs on each inspection cycle, "
    "typically annually or after severe weather. It is most acute at utility scale, where the "
    "volume of imagery makes exhaustive human review economically unattractive, and it is growing "
    "in importance as installed capacity increases.",

    "Solving the problem matters for three reasons. It recovers generation that is currently lost "
    "to faults that go unnoticed between inspection cycles; it reduces a safety hazard, since "
    "prolonged hot spots can lead to backsheet damage and, in rare cases, fire; and it lowers the "
    "cost of operations and maintenance, which improves the economics of solar generation "
    "relative to alternatives. An automated classifier that is both accurate and explainable "
    "would allow the human inspector to concentrate on the small proportion of images that "
    "genuinely require judgement.",
]

CH1_OBJECTIVES = [
    "The aim of this project is to determine whether, and to what extent, deep learning can "
    "perform fine-grained fault classification of photovoltaic modules from infrared thermographic "
    "imagery, and whether a Vision Transformer offers any measurable advantage over a "
    "convolutional neural network on that task.",

    "The following objectives were set in order to achieve that aim:",

    "1. Identify, obtain and characterise a public infrared photovoltaic dataset of sufficient "
    "scale and class granularity to support a twelve-class classification study.",

    "2. Establish a reproducible preprocessing and data-splitting pipeline that handles the severe "
    "class imbalance inherent to inspection data, in which healthy modules greatly outnumber "
    "faulty ones.",

    "3. Implement and fine-tune a convolutional baseline, ResNet-18, using ImageNet transfer "
    "learning.",

    "4. Implement and fine-tune a Vision Transformer, ViT-Small, under identical data, "
    "optimisation and evaluation conditions so that the architectural comparison is controlled.",

    "5. Evaluate both models on a held-out test set using metrics appropriate to imbalanced data, "
    "specifically macro-F1 alongside accuracy, and contextualise the results against a "
    "majority-class baseline.",

    "6. Establish whether any observed difference between the two architectures is statistically "
    "significant rather than a product of sampling variation.",

    "7. Apply Grad-CAM explainability to both models in order to verify that predictions are "
    "grounded in genuine thermal fault signatures rather than in background or framing artefacts.",

    "8. Report the findings honestly, including negative results, and identify the limitations "
    "that constrain deployment together with concrete directions for future work.",
]

CH1_METHODOLOGY = [
    "The project follows a quantitative, experimental methodology built around a single controlled "
    "comparison. Two model architectures form the independent variable; every other factor, "
    "including the data split, augmentation, optimiser family, batch size, epoch budget, "
    "early-stopping rule, loss function and evaluation protocol, is held constant between them. "
    "This design means that any difference in measured performance can be attributed to the "
    "architecture rather than to an incidental difference in training conditions.",

    "Data were obtained from a single public source, the InfraredSolarModules dataset, and split "
    "once into training, validation and test partitions using stratified sampling so that the "
    "class proportions of the full dataset are preserved in each partition. The test partition was "
    "reserved for final reporting and was not consulted during architecture selection, "
    "hyperparameter choice or early stopping, which used the validation partition exclusively.",

    "Evaluation is layered rather than resting on a single figure. A majority-class baseline "
    "establishes the floor against which any claimed learning must be judged, which matters "
    "acutely on data where one class accounts for half the images. Macro-averaged F1 is used as "
    "the headline metric because it weights every fault class equally regardless of frequency, "
    "and accuracy is reported alongside it for comparability with the literature. Per-class "
    "precision, recall and F1 are inspected to locate specific failure modes, and confusion "
    "matrices are used to determine whether errors are random or structured. The twelve-class "
    "problem is additionally collapsed to a binary healthy-versus-faulty task, which separates "
    "the model's ability to detect that something is wrong from its ability to name the fault. "
    "McNemar's paired test is applied to the two models' predictions on the same test images to "
    "test whether the difference between them is statistically significant.",

    "Explainability is treated as a first-class part of the evaluation rather than as a "
    "presentational addition. Grad-CAM is applied to both trained models so that the spatial "
    "evidence behind individual predictions can be inspected. A model that reaches a given "
    "accuracy by attending to the correct thermal anomaly is more trustworthy, and more likely to "
    "generalise, than one that reaches the same accuracy by exploiting an incidental correlation "
    "in the imagery.",

    "The implementation is carried out in Python using PyTorch, with the timm library supplying "
    "pretrained transformer weights and scikit-learn supplying the evaluation metrics and "
    "statistical tests. All work is conducted in a single reproducible notebook with a fixed "
    "random seed, and the environment, model weights and results table are recorded so that the "
    "experiment can be repeated.",
]

CH1_LEGAL = [
    "Data protection and privacy. The dataset used in this project contains only thermal imagery "
    "of photovoltaic hardware. Individual modules are cropped from larger survey frames, and the "
    "released images carry no geolocation, no site identifier, no timestamp and no imagery of "
    "people. No personal data as defined by the UK General Data Protection Regulation is therefore "
    "processed at any point, and no data protection impact assessment was required. Had the "
    "project used raw aerial survey footage rather than cropped module images, the position would "
    "differ, since aerial imagery of a working site can incidentally capture personnel and "
    "surrounding private property.",

    "Licensing and intellectual property. The InfraredSolarModules dataset is published openly by "
    "RaptorMaps for research use, and the terms of that release were observed. All software "
    "libraries used are open source under permissive licences, principally BSD and Apache 2.0, and "
    "the pretrained ImageNet weights used for transfer learning are distributed for research "
    "purposes by their respective maintainers. No proprietary code, data or model weights were "
    "used, and no confidential information from any commercial operator was accessed.",

    "Research integrity. One matter is recorded explicitly. The project brief originally referred "
    "to a multi-modal dataset pairing thermal imagery with current-voltage curve measurements, "
    "attributed to a 2023 IEEE Transactions on Power Systems publication. Systematic searching "
    "failed to locate any such dataset or publication, and the reference could not be verified "
    "against any bibliographic record. Rather than cite a source that could not be confirmed to "
    "exist, the multi-modal component was removed from scope and the project was re-scoped around "
    "a verifiable public dataset. This decision is documented in the notebook and revisited in the "
    "discussion of future work. Citing an unverifiable source would have constituted a breach of "
    "research integrity irrespective of intent, and the re-scoping is regarded here as a "
    "methodological strength rather than a compromise.",

    "Professional considerations. The work is conducted in a manner consistent with the British "
    "Computer Society Code of Conduct, in particular the duties of competence, integrity and due "
    "regard for public interest. The most significant professional consideration is the honest "
    "communication of capability. A classifier achieving 61% twelve-class accuracy is not fit for "
    "unsupervised deployment, and this report states that plainly. Overstating such a system's "
    "reliability could lead an operator to reduce human inspection on the strength of it, with "
    "direct safety consequences, since an undetected hot spot is a fire risk. The results are "
    "therefore presented with their false-alarm rates and failure modes intact.",

    "Social and environmental considerations. The intended social effect of automated inspection "
    "is positive, in that it lowers the operating cost of renewable generation and reduces a "
    "physical safety hazard. Two countervailing considerations deserve acknowledgement. The first "
    "is labour displacement: automation of image triage reduces demand for manual inspection work, "
    "though in practice the more likely outcome is a shift towards supervisory review of "
    "flagged cases rather than wholesale replacement. The second is the energy cost of model "
    "training itself, which is modest here, amounting to a few GPU-hours on a single device, but "
    "which is a legitimate consideration in a project whose stated motivation is environmental.",
]

CH1_BACKGROUND = [
    "A photovoltaic module converts incident solar radiation into electrical energy through the "
    "photovoltaic effect in semiconductor cells, typically crystalline silicon. When a cell or "
    "group of cells cannot export the energy it absorbs, whether because of physical damage, "
    "shading, soiling or an electrical fault elsewhere in the string, that energy is dissipated as "
    "heat. The affected region therefore becomes measurably warmer than its surroundings, and this "
    "temperature differential is what infrared thermography detects.",

    "Different failure modes produce different thermal patterns, and it is this correspondence "
    "that makes automated classification plausible. A single overheating cell produces a compact "
    "bright region. An activated bypass diode, which short-circuits a whole substring to protect "
    "it, produces a bright band covering roughly a third of the module. A module that has gone "
    "entirely offline appears uniformly warm because none of the absorbed energy is being "
    "exported. Vegetation and structural shading produce irregular cool regions with "
    "characteristic shapes, while soiling produces smaller localised warm patches where "
    "accumulated dirt blocks incident light. The diagnostic conventions surrounding these "
    "signatures are codified in standards such as IEC 62446-3, which governs outdoor infrared "
    "inspection of photovoltaic systems.",

    "The classification task is harder than this description implies, for two reasons that recur "
    "throughout this report. First, several signatures are genuinely similar at the resolution "
    "available: a diffuse hot spot and a partially activated diode can present almost "
    "identically. Second, thermal appearance depends on operating conditions. Irradiance, ambient "
    "temperature, wind speed and the module's electrical operating point all shift the absolute "
    "temperatures observed, so a classifier must learn relative spatial patterns rather than "
    "absolute intensities.",

    "On the modelling side, two architectural families dominate contemporary image classification. "
    "Convolutional neural networks build representations hierarchically from local receptive "
    "fields, encoding a strong prior that nearby pixels are related and that features are "
    "translation-equivariant. Vision Transformers instead partition an image into patches and "
    "apply self-attention across all of them, allowing any patch to influence any other from the "
    "first layer onwards. The transformer's weaker inductive bias is generally understood to make "
    "it more data-hungry but potentially more capable of modelling long-range spatial "
    "relationships, which is precisely the property that motivated the central hypothesis of this "
    "project.",
]

CH1_STRUCTURE = [
    "The remainder of this report is organised as follows.",

    "Chapter 2 reviews the literature on photovoltaic fault detection and the technologies "
    "available for the task. It examines prior work applying deep learning to infrared "
    "photovoltaic imagery, identifies the gap that this project addresses, and critically compares "
    "the candidate architectures, explainability methods and software frameworks that were "
    "considered.",

    "Chapter 3 describes the implementation. It covers dataset acquisition and characterisation, "
    "the exploratory analysis that shaped the design decisions, the preprocessing and splitting "
    "strategy, the two model architectures and the transfer-learning configuration applied to "
    "each, the training procedure, and the specific difficulties encountered, most notably the "
    "handling of severe class imbalance and the adaptation of Grad-CAM to a transformer backbone.",

    "Chapter 4 presents the evaluation and results. It reports the headline comparison, the "
    "baseline contextualisation, per-class behaviour, confusion structure, the binary detection "
    "reframing, the statistical significance test and the Grad-CAM analysis, and positions the "
    "outcome against comparable published work.",

    "Chapter 5 concludes, assessing the extent to which each objective was met, setting out future "
    "work, and reflecting critically on the conduct of the project.",
]

# --------------------------------------------------------------------------
# Chapter 2 - Literature and Technology Review
# --------------------------------------------------------------------------
CH2_INTRO = [
    "This chapter establishes the context for the project in two parts. The literature review "
    "examines published work on automated fault detection in photovoltaic modules from infrared "
    "imagery, evaluates its strengths and limitations, and identifies the specific gap that this "
    "project addresses. The technology review then assesses the architectures, explainability "
    "methods and software tools that were candidates for the implementation, and justifies the "
    "selections made.",
]

CH2_LIT = [
    "Infrared thermography as a diagnostic technique for photovoltaic systems is well established "
    "and predates any application of deep learning to it. Tsanakas, Ha and Buerhop [19] provide a "
    "comprehensive review of thermographic fault diagnosis in operating crystalline-silicon "
    "modules, cataloguing the failure modes visible in the thermal spectrum and the conditions "
    "under which they can reliably be observed. Their review is valuable in establishing the "
    "physical basis of the task, but it is explicitly concerned with manual and rule-based "
    "diagnosis, and it identifies the interpretation of large image volumes as an open practical "
    "problem. That observation motivates the machine learning work that followed.",

    "Akram et al. [6] represent an influential early application of convolutional networks to this "
    "domain. They apply transfer learning from ImageNet-pretrained networks to infrared "
    "photovoltaic imagery and report accuracies approaching 99%. The methodological contribution "
    "is genuine, particularly their demonstration that features learned on natural RGB images "
    "transfer usefully to single-channel thermal data, a finding this project relies upon "
    "directly. The reported performance nonetheless requires careful interpretation. Their task is "
    "essentially binary, separating defective from non-defective modules, and their dataset is "
    "private and comparatively small. A 99% figure on a two-class problem is not comparable to "
    "performance on a twelve-class problem, and the absence of a public dataset means the result "
    "cannot be independently reproduced. This is a recurring weakness across the field.",

    "Kellil, Aissat and Mellit [7] extend the approach to a multi-class setting, diagnosing "
    "several fault categories from field imagery captured under Algerian climatic conditions, and "
    "report accuracies in the range of 92% to 98%. Their work is notable for using genuine field "
    "data rather than laboratory-induced faults, which strengthens its external validity. Two "
    "limitations bear on the present project. Their class taxonomy is coarser, distinguishing four "
    "to six categories rather than twelve, and, critically, their imagery is of substantially "
    "higher resolution than the data used here. Their results therefore establish an upper bound "
    "achievable with good imagery rather than a directly comparable benchmark.",

    "The dataset central to this project was released by Millendorf, Obropta and Vadhavkar [1] "
    "and is, to the author's knowledge, the largest public infrared photovoltaic dataset with "
    "fine-grained anomaly labels. Their accompanying paper reports a ResNet-50 baseline achieving "
    "approximately 62% accuracy on the twelve-class problem. That figure is far below the "
    "accuracies reported by Akram et al. and Kellil et al., and the discrepancy is instructive "
    "rather than contradictory: it reflects a genuinely harder task specification on genuinely "
    "harder data. The dataset's images are only 24 by 40 pixels, and the class taxonomy "
    "distinguishes between fault types that are visually adjacent. The paper's principal "
    "limitation is that it establishes a baseline without systematically exploring what limits "
    "performance, and it predates the widespread adoption of transformer architectures in vision.",

    "That gap defines the contribution of this project. Vision Transformers, introduced by "
    "Dosovitskiy et al. [3], model global relationships between image patches through "
    "self-attention from the first layer, in contrast to the progressively expanding receptive "
    "fields of convolutional networks. The architectural argument for applying them here is "
    "specific and testable: several photovoltaic fault signatures, notably diode activation and "
    "offline modules, are defined by the thermal state of the module as a whole rather than by any "
    "single localised feature, and self-attention is in principle better suited to such spatially "
    "distributed evidence. Against this, the transformer literature consistently finds these "
    "models to be more data-hungry than convolutional networks. Dosovitskiy et al. themselves note "
    "that Vision Transformers underperform comparable convolutional models when trained on "
    "mid-sized datasets and only overtake them at very large scale, and Touvron et al. [16] and "
    "Steiner et al. [17] subsequently showed that heavy augmentation, regularisation and "
    "distillation are needed to make transformers competitive in lower-data regimes. The 14,000 "
    "training images available here sit firmly within the regime where that caution applies.",

    "Class imbalance is the second consistent theme in the literature and is intrinsic to "
    "inspection data, since most inspected modules are healthy. Buda, Maki and Mazurowski [21] "
    "conduct a systematic study of imbalance in convolutional networks and find that oversampling "
    "the minority class is generally the most effective mitigation and, unlike in classical "
    "machine learning, does not typically cause the overfitting that might be expected. Their "
    "finding directly informs the sampling strategy adopted in this project. A weakness of much "
    "of the applied photovoltaic literature is that imbalance is handled implicitly or not at all, "
    "and results are reported as overall accuracy, a metric that an imbalanced dataset renders "
    "close to meaningless: on the dataset used here, predicting the majority class unconditionally "
    "achieves 50% accuracy while learning nothing.",

    "Explainability forms the third strand. Selvaraju et al. [4] introduced Grad-CAM, which uses "
    "the gradient of a class score with respect to convolutional feature maps to produce a "
    "class-discriminative localisation heatmap. It is architecture-agnostic among convolutional "
    "networks and requires no retraining, which makes it the natural choice for post-hoc analysis. "
    "Its application to transformers is less clean, since transformers have no convolutional "
    "feature map, and the standard workaround of reshaping token embeddings into a spatial grid is "
    "an approximation. Chefer, Gur and Wolf [5] and Abnar and Zuidema [8] propose "
    "transformer-native alternatives based on attention propagation and rollout, which are "
    "theoretically better founded for this architecture. Their methods were not adopted here, for "
    "a reason worth stating: using different explanation methods for the two models would have "
    "introduced a confound into a comparison whose value rests on holding everything but the "
    "architecture constant. The resulting approximation is acknowledged as a limitation.",

    "Taken together, the literature supports three positions adopted in this project. Transfer "
    "learning from ImageNet is effective on thermal imagery despite the domain shift. Macro-F1 "
    "rather than accuracy must be the headline metric on imbalanced inspection data. And the "
    "expectation that a Vision Transformer will outperform a convolutional network is contingent "
    "on data scale and image resolution, neither of which is favourable here, which makes the "
    "comparison genuinely open rather than a foregone conclusion.",
]

CH2_TECH = [
    "Dataset. Three options were considered. The first was the multi-modal thermal and "
    "current-voltage dataset named in the original brief, which was discarded once it could not be "
    "verified to exist. The second was to construct a dataset from publicly available aerial "
    "survey footage, which was rejected as infeasible: labelling twelve fault classes at scale "
    "requires domain expertise not available to this project, and the resulting labels would not "
    "be independently verifiable. The third, adopted here, was the InfraredSolarModules dataset "
    "[1], which is public, sizeable at 20,000 images, expertly labelled, and already used as a "
    "benchmark, allowing results to be compared against published figures.",

    "Convolutional architecture. ResNet-18 [2] was selected as the convolutional representative. "
    "Deeper variants, ResNet-50 and beyond, and alternative families such as EfficientNet and "
    "DenseNet, were considered. ResNet-18 was preferred on three grounds. Its residual connections "
    "are the standard solution to degradation in deep networks and are well understood; at 11.2 "
    "million parameters it is proportionate to a 14,000-image training set, where a deeper network "
    "would overfit more readily; and its parameter count is close enough to ViT-Small's 21.7 "
    "million that the comparison is not confounded by a capacity difference of an order of "
    "magnitude. Its speed also matters given the eventual edge-deployment context.",

    "Transformer architecture. ViT-Small [3] was selected as the transformer representative, in "
    "its ImageNet-pretrained form supplied through the timm library [13]. ViT-Base and ViT-Large "
    "were rejected as disproportionate to the dataset size, since both would be expected to "
    "overfit severely on 14,000 images. Hierarchical transformers such as the Swin Transformer "
    "[18] were considered and are arguably a stronger fit for low-resolution imagery, since their "
    "windowed attention reintroduces a degree of locality bias. They were not selected because "
    "doing so would have blurred the architectural contrast the project set out to test: the "
    "research question concerns pure global self-attention against pure local convolution, and a "
    "hybrid confounds that comparison. The Swin Transformer is instead recommended as future work.",

    "Transfer learning strategy. Training either architecture from random initialisation on 14,000 "
    "low-resolution images was rejected as certain to underperform, particularly for the "
    "transformer. ImageNet-pretrained weights [11] were therefore used for both models, with full "
    "fine-tuning rather than frozen feature extraction, since the domain shift from natural RGB "
    "images to single-channel thermal imagery is substantial and the early layers benefit from "
    "adaptation. Applying the same strategy to both models keeps the comparison controlled.",

    "Imbalance handling. Three mitigations were assessed. Undersampling the majority class would "
    "have discarded 8,500 healthy images and with them the model's ability to characterise normal "
    "appearance. Synthetic oversampling of the minority classes was rejected as ill-suited to "
    "image data, where interpolation between thermal images produces physically meaningless "
    "results. The approach adopted combines weighted random sampling during training, following "
    "the recommendation of Buda et al. [21], with inverse-frequency class weighting in the loss "
    "function. The consequences of this combination are examined in Chapter 4, since it is the "
    "direct cause of the high false-alarm rate observed.",

    "Explainability. Grad-CAM [4] was selected over attention rollout [8] and over the "
    "transformer-specific relevance propagation of Chefer et al. [5] for the reason given above: "
    "the comparison requires one explanation method applied identically to both models. Grad-CAM "
    "is the only candidate that admits an implementation for both architectures without changing "
    "method between them.",

    "Software and infrastructure. PyTorch [12] was chosen over TensorFlow for its dynamic "
    "execution model, which simplifies the custom reshape transform required to apply Grad-CAM to "
    "a transformer, and for the maturity of its ecosystem. The timm library [13] supplies "
    "pretrained transformer weights in a form directly comparable to torchvision's convolutional "
    "models. Scikit-learn [15] provides the evaluation metrics and the McNemar implementation "
    "[14][22]. Training was conducted in Google Colab on an NVIDIA Tesla T4 GPU, which provided "
    "sufficient capacity for models of this size within the project timescale without requiring "
    "dedicated hardware.",
]

CH2_SUMMARY = [
    "The literature establishes that infrared thermography provides a physically sound basis for "
    "photovoltaic fault diagnosis, and that convolutional networks with ImageNet transfer learning "
    "perform well on the task. It also reveals a systematic tension in the reported figures: very "
    "high accuracies are reported on private, higher-resolution datasets with coarse class "
    "taxonomies, while the one substantial public benchmark with fine-grained labels supports only "
    "around 62% accuracy. This project is positioned against the harder public benchmark, which "
    "makes its absolute numbers appear modest but its findings verifiable and comparable.",

    "The principal benefit of the technologies selected is that they permit a genuinely controlled "
    "architectural comparison: two pretrained backbones of comparable scale, trained on identical "
    "data with identical optimisation, evaluated with identical metrics and explained with an "
    "identical method. The principal limitation is equally clear. The dataset's 24 by 40 pixel "
    "native resolution constrains every model trained on it, and both the literature on "
    "data-hungry transformers and the physics of the imaging task suggest this constraint will "
    "bear more heavily on the transformer than on the convolutional network. That expectation is "
    "tested directly in Chapter 4.",
]

# --------------------------------------------------------------------------
# Chapter 3 - Implementation
# --------------------------------------------------------------------------
CH3_IMPL = [
    "This chapter describes how the methodology of Section 1.3 was realised. The implementation is "
    "contained in a single Jupyter notebook executed on Google Colab, structured so that it runs "
    "end to end from data acquisition to artefact export. The sections below follow that order.",

    "3.1 Data Acquisition and Characterisation",

    "The InfraredSolarModules dataset [1] was obtained directly from its public repository within "
    "the notebook, so that acquisition is reproducible rather than dependent on a manual download. "
    "The archive contains 20,000 single-channel infrared images together with a JSON metadata file "
    "mapping each image to one of twelve class labels. The metadata were parsed into a pandas "
    "dataframe pairing each file path with its label, which formed the index for all subsequent "
    "processing.",

    "Two properties of the data were established immediately, and both shaped every design "
    "decision that followed.",

    "[[TAB:class_dist|Class distribution of the InfraredSolarModules dataset]]",

    "The first property is severe class imbalance. The healthy No-Anomaly class accounts for "
    "exactly half the dataset at 10,000 images, while the rarest class, Diode-Multi, contains only "
    "175. The ratio between largest and smallest class is 57 to 1. This distribution is not an "
    "artefact of collection but a faithful reflection of operational reality, since most inspected "
    "modules are indeed healthy, which means it cannot simply be engineered away without making "
    "the task unrepresentative.",

    "[[FIG:fig_class_distribution.png|Class distribution across the twelve fault categories]]",

    "The second property is the native image resolution, which is only 24 by 40 pixels in "
    "single-channel greyscale. This is extremely small by the standards of modern image "
    "classification, where 224 by 224 is a common minimum. The consequence, examined throughout "
    "this report, is that the total spatial information available per image is on the order of a "
    "thousand pixels. Upsampling to the resolution expected by pretrained backbones does not "
    "create information that was not captured; it only makes the existing information compatible "
    "with the network's input layer.",

    "[[FIG:fig_samples.png|One representative example from each of the twelve classes at native "
    "resolution]]",

    "Inspection of one example per class confirms both the promise and the difficulty of the task. "
    "The Diode class shows a clear bright vertical band corresponding to an activated bypass "
    "diode, and the Cell class shows a compact bright point, both readily distinguishable. "
    "Hot-Spot and Hot-Spot-Multi, by contrast, present as diffuse warm regions that are visually "
    "close to one another and to a partially activated diode. This qualitative observation "
    "anticipates the per-class results reported in Chapter 4 with some precision.",

    "3.2 Preprocessing and Data Splitting",

    "The dataset was partitioned once, using stratified sampling on the class label so that each "
    "partition preserves the class proportions of the whole. A two-stage split was used, first "
    "separating the training set and then dividing the remainder equally between validation and "
    "test.",

    "[[TAB:split|Stratified partitioning of the 20,000 images]]",

    "The test partition was used exactly once, to produce the figures reported in Chapter 4. All "
    "model selection, early stopping and hyperparameter decisions relied on the validation "
    "partition. This separation is what allows the reported test figures to be treated as an "
    "estimate of generalisation rather than as an optimistically selected result.",

    "Images were converted from single-channel greyscale to three channels by replication, since "
    "both pretrained backbones expect three-channel input, then resized to 224 by 224 using "
    "bilinear interpolation and normalised using the ImageNet channel statistics that the "
    "pretrained weights were computed under. Training images additionally received random "
    "horizontal and vertical flipping and small random rotations. Augmentation was kept "
    "deliberately conservative: aggressive geometric or photometric transformation risks "
    "destroying the thermal signatures that distinguish the classes, and at 24 by 40 pixels there "
    "is little spatial redundancy to absorb such distortion. Validation and test images received "
    "resizing and normalisation only, with no augmentation, so that evaluation reflects the data "
    "as captured.",

    "3.3 Handling Class Imbalance",

    "Class imbalance was addressed at two points in the pipeline, and this decision has "
    "consequences that run through the entire results chapter, so it is set out in detail here.",

    "At the data-loading stage, a WeightedRandomSampler was applied to the training loader. Each "
    "training example was assigned a sampling weight inversely proportional to the frequency of "
    "its class, so that a Diode-Multi image, of which there are 175, is drawn far more often per "
    "epoch than a No-Anomaly image, of which there are 10,000. The effect is that each training "
    "batch is approximately class-balanced even though the underlying dataset is not. This follows "
    "the recommendation of Buda et al. [21], whose systematic study found oversampling to be the "
    "most reliable mitigation for convolutional networks.",

    "At the loss stage, the cross-entropy criterion was given per-class weights, again inversely "
    "proportional to class frequency, so that a misclassified minority-class example contributes "
    "more to the gradient than a misclassified majority-class example.",

    "Applying both mechanisms together is a deliberate choice and a defensible one, but it is also "
    "an aggressive one, and it is the direct cause of the most conspicuous behaviour in the "
    "results: both models systematically over-predict faults. Recall on the healthy No-Anomaly "
    "class falls to 0.45 to 0.50 while precision on it remains at 0.97 to 0.98. In other words, "
    "when a model declares a module healthy it is almost always right, but it declares only about "
    "half of the genuinely healthy modules to be so. For a screening application this bias errs in "
    "the safer direction, since a missed fault is more costly than a false alarm, but it is a "
    "designed-in bias rather than an emergent property, and Chapter 4 quantifies its cost.",

    "3.4 Model Architectures",

    "ResNet-18 was instantiated from torchvision with ImageNet-pretrained weights. The final fully "
    "connected layer, which outputs 1,000 ImageNet classes, was replaced with a new linear layer "
    "of twelve outputs, randomly initialised. All layers were left trainable rather than freezing "
    "the backbone, because the domain shift from natural RGB photographs to single-channel thermal "
    "imagery is substantial enough that the early convolutional filters benefit from adaptation. "
    "The resulting model has 11.2 million trainable parameters.",

    "ViT-Small was instantiated through the timm library [13] in its patch-16, 224-pixel "
    "configuration with ImageNet-pretrained weights, and its classification head was likewise "
    "replaced with a twelve-output layer. The model divides each 224 by 224 input into 196 patches "
    "of 16 by 16 pixels, embeds each into a 384-dimensional token, prepends a learnable class "
    "token, adds positional embeddings, and applies twelve transformer encoder blocks with six "
    "attention heads each. Classification is performed on the final class-token representation. "
    "The resulting model has 21.7 million trainable parameters, roughly twice the convolutional "
    "baseline.",

    "One consequence of the patch mechanism is worth stating explicitly, because it underpins the "
    "principal finding of this project. Each 16 by 16 patch of the upsampled input corresponds to "
    "an area of roughly 1.7 by 2.9 pixels in the original 24 by 40 image. A substantial proportion "
    "of the tokens the transformer reasons over therefore contain interpolated values rather than "
    "independently measured ones. The self-attention mechanism is, in a meaningful sense, "
    "attending to detail that the sensor never recorded.",

    "3.5 Training Procedure",

    "Both models were trained by an identical routine, differing only in learning rate. A shared "
    "training function performed the epoch loop, ran validation after each epoch, tracked "
    "validation macro-F1, applied early stopping, and retained the weights from the best epoch "
    "rather than the last.",

    "[[TAB:hyper|Training configuration, held constant across both models]]",

    "Two settings warrant justification. Macro-F1 rather than validation loss was used as the "
    "early-stopping criterion, because on imbalanced data validation loss can improve while "
    "minority-class performance deteriorates, and macro-F1 is the quantity the project actually "
    "cares about. The learning rate was set lower for the transformer than for the convolutional "
    "network, at 1e-4 against 3e-4, following standard practice for transformer fine-tuning, where "
    "higher rates are known to destabilise pretrained attention weights. This is the only "
    "deliberate asymmetry between the two training runs, and it favours the transformer rather "
    "than disadvantaging it.",

    "Random seeds for Python, NumPy and PyTorch were fixed at 42. Full bit-level determinism was "
    "not enforced, since cuDNN's non-deterministic kernel selection would have to be disabled at a "
    "substantial cost in training time. Re-execution therefore reproduces the reported figures "
    "closely but not exactly, a limitation revisited in Section 5.3.",

    "3.6 Difficulties Encountered",

    "Three implementation problems required non-trivial solutions and are described here in "
    "preference to routine steps.",

    "The first was adapting Grad-CAM to the transformer. Grad-CAM [4] operates on convolutional "
    "feature maps with explicit spatial structure, taking the gradient of the class score with "
    "respect to those maps and using the channel-wise average as an importance weight. A "
    "transformer has no such feature map; its intermediate representation is a sequence of 197 "
    "tokens, one class token and 196 patch tokens, each a 384-dimensional vector with no intrinsic "
    "spatial arrangement. The solution was a reshape transform applied at the final encoder block: "
    "the class token is discarded and the remaining 196 patch tokens are reshaped into a 14 by 14 "
    "grid matching the original patch layout, producing a tensor that Grad-CAM can process as "
    "though it were a convolutional feature map. This works because the patch tokens retain "
    "positional correspondence to image regions through the positional embeddings, but it remains "
    "an approximation, since attention has already mixed information across all positions by that "
    "depth. The alternative would have been to use a transformer-native method [5][8], which was "
    "rejected because using different explanation methods for the two models would confound the "
    "comparison.",

    "The second was the choice of Grad-CAM target layer. For ResNet-18 the natural target is the "
    "final convolutional block, where features are most semantically abstract while retaining a 7 "
    "by 7 spatial grid. For ViT-Small, targeting the final normalisation layer initially produced "
    "diffuse, uninformative maps; targeting the last encoder block instead yielded interpretable "
    "localisation. This asymmetry in tuning effort is itself a finding worth recording: "
    "explainability tooling for transformers remains less mature and less robust to configuration "
    "than its convolutional equivalent.",

    "The third was diagnosing the healthy-class recall collapse. Early evaluation showed both "
    "models achieving high macro-F1 while misclassifying roughly half of all healthy modules, "
    "which initially appeared to be a defect. Inspecting the confusion matrices established that "
    "it was not a bug but the intended consequence of applying both weighted sampling and weighted "
    "loss simultaneously, each pushing the decision boundary away from the majority class. The "
    "configuration was retained deliberately, since for a screening tool the resulting bias is the "
    "safer one, but the diagnosis prompted the addition of the binary-detection analysis in "
    "Section 4.4, which was not part of the original plan and which turned out to be the clearest "
    "way to demonstrate that the models do work.",

    "3.7 Evaluation and Reproducibility Artefacts",

    "Beyond standard accuracy and macro-F1, three additional analyses were implemented. A "
    "majority-class baseline predicts No-Anomaly unconditionally, establishing the floor against "
    "which learning is judged. A binary reframing collapses the twelve classes into healthy and "
    "faulty and re-scores both models' existing predictions, separating detection from "
    "identification without retraining. McNemar's test [14][22] is computed on the paired "
    "contingency table of the two models' predictions over the same test images, testing whether "
    "the difference between them is statistically significant.",

    "On completion, the notebook exports both models' weights, the comparison table as CSV, and a "
    "full record of the software environment, so that the experiment can be reconstructed.",

    "[[TAB:env|Execution environment]]",

    "3.8 Verification of the Implementation",

    "Because the project's conclusions rest entirely on the correctness of the pipeline, several "
    "checks were built into the implementation rather than relying on the results appearing "
    "plausible.",

    "Split integrity was verified by confirming that the three partitions contain 14,000, 3,000 "
    "and 3,000 images with no overlap of file paths, and that the class proportions of each "
    "partition match those of the full dataset to within rounding. Had stratification failed, the "
    "rarest classes could plausibly have been absent from the test partition altogether, which "
    "would have made the per-class results meaningless.",

    "The sampler was verified by drawing several training batches and inspecting their label "
    "distributions, confirming that the classes appear in approximately equal proportion despite "
    "the 57 to 1 imbalance in the underlying data. Without this check, a silently misconfigured "
    "sampler would have produced results that looked like a modelling failure on the minority "
    "classes rather than a data-loading defect.",

    "The additional analyses added late in the project, the majority-class baseline, the binary "
    "reframing and McNemar's test, were each exercised on constructed inputs with known answers "
    "before being applied to the real predictions. The baseline was checked against a vector of "
    "constant predictions, for which the expected accuracy is exactly the majority-class share; "
    "the binary reframing was checked against a small hand-built label mapping; and McNemar's "
    "implementation was checked against a contingency table with a known chi-squared value. This "
    "mattered because a statistical test that silently computes the wrong quantity produces a "
    "p-value that looks entirely credible.",

    "Model instantiation was verified by confirming the trainable parameter counts, 11.2 million "
    "and 21.7 million, against the published figures for each architecture, and by checking that "
    "the replaced classification heads output exactly twelve logits. A mismatch here, for example "
    "a head left at 1,000 ImageNet outputs, would not necessarily raise an error but would "
    "invalidate every subsequent metric.",

    "Finally, the evaluation path was verified to run in inference mode with gradients disabled "
    "and with the augmentation pipeline inactive, so that reported test performance reflects the "
    "data as captured. Both models were evaluated within the same function on the same batches, "
    "which is also what makes the paired McNemar test valid, since the test requires that both "
    "models be scored on identical images in identical order.",
]

# --------------------------------------------------------------------------
# Chapter 4 - Evaluation and Results
# --------------------------------------------------------------------------
CH4_EVAL = [
    "This chapter reports the outcome of the experiment. All figures derive from the held-out test "
    "set of 3,000 images, which was used once and was not consulted during training or model "
    "selection.",

    "4.1 Training Behaviour",

    "[[FIG:fig_hist_cnn.png|ResNet-18 training and validation loss and accuracy by epoch]]",

    "[[FIG:fig_hist_vit.png|ViT-Small training and validation loss and accuracy by epoch]]",

    "The training curves show a clear and important pattern. ResNet-18 reaches approximately 91% "
    "training accuracy while validation accuracy plateaus near 62%, and validation loss stops "
    "improving after roughly epoch 8 while training loss continues to fall. This is overfitting, "
    "and it is not marginal. The model has sufficient capacity to memorise a substantial part of "
    "the 14,000-image training set, and the conservative augmentation policy adopted in Section "
    "3.2, itself a consequence of the low resolution, provides limited resistance to it. Early "
    "stopping on validation macro-F1 prevented the final model from being taken from the most "
    "overfitted epoch, but the gap indicates that the ceiling here is set by the information "
    "content of the data rather than by model capacity. Adding parameters would not help.",

    "4.2 Headline Comparison",

    "[[TAB:headline|Test-set performance of both models against the majority-class baseline]]",

    "ResNet-18 outperforms ViT-Small on both metrics, by 3.6 percentage points of accuracy and "
    "0.041 of macro-F1, while using roughly half the parameters and running approximately 2.2 "
    "times faster per image. The central hypothesis of this project, that global self-attention "
    "would confer an advantage on diffuse thermal faults, is therefore not supported. This is "
    "reported as a genuine negative result rather than reframed, since the experiment was designed "
    "to test the hypothesis and it tested it fairly: both models received identical data, "
    "identical preprocessing, identical optimisation budget and identical evaluation, and the only "
    "deliberate asymmetry, the lower transformer learning rate, favoured the transformer.",

    "The latency figures should be treated as indicative rather than precise. The benchmark was "
    "not synchronised against the GPU's asynchronous execution queue, so the absolute "
    "millisecond values carry measurement error. The relative conclusion, that the transformer is "
    "roughly twice as slow, is robust to that error and is consistent with the parameter counts "
    "and the quadratic cost of attention over 197 tokens.",

    "4.3 Contextualising Against the Baseline",

    "The majority-class baseline is essential to interpreting these numbers. Predicting No-Anomaly "
    "unconditionally achieves 50.0% accuracy, because that class comprises exactly half the test "
    "set, but only 0.056 macro-F1. Against that floor, the models' accuracy gains of 7.5 and 11.1 "
    "percentage points look modest, whereas their macro-F1 gains, from 0.056 to 0.537 and 0.578, "
    "are an order of magnitude. This is a concrete demonstration of why accuracy is the wrong "
    "headline metric on imbalanced inspection data, and why macro-F1 is reported first throughout "
    "this chapter. A reader encountering only the accuracy figures could reasonably conclude that "
    "the models had learned very little; the macro-F1 figures show that they have learned a great "
    "deal about the eleven minority classes that accuracy is structurally insensitive to.",

    "4.4 Per-Class Behaviour and Confusion Structure",

    "[[TAB:perclass|Per-class precision, recall and F1 for both models on the test set]]",

    "Three patterns emerge, and all three are consistent with the physical reasoning set out in "
    "Section 1.5.",

    "Faults with a distinct, spatially coherent thermal signature are classified reliably. Diode "
    "reaches F1 of 0.90 for the CNN and 0.85 for the ViT, Diode-Multi 0.88 and 0.89, and Cracking "
    "0.69 and 0.67. These correspond exactly to the classes identified as visually separable when "
    "the sample images were inspected in Section 3.1. Notably, Diode-Multi achieves this despite "
    "having only 175 examples in the whole dataset and 26 in the test set, which indicates that "
    "the imbalance handling succeeded in its purpose: a distinctive signature can be learned from "
    "very few examples.",

    "Faults that are subtle or mutually similar are classified poorly. Hot-Spot, Hot-Spot-Multi, "
    "Offline-Module and Soiling range from F1 of 0.26 to 0.45. The confusion matrices show these "
    "errors are structured rather than random: Hot-Spot and Hot-Spot-Multi are confused with each "
    "other, and Offline-Module is confused with diffuse warm classes. This is not arbitrary "
    "failure. The distinction between a single hot spot and multiple hot spots depends on "
    "resolving whether two warm regions are separate, which at 24 by 40 pixels is frequently "
    "undecidable even for a human observer.",

    "The healthy class shows the imbalance trade-off in its clearest form. Precision on "
    "No-Anomaly is 0.98 for the CNN and 0.97 for the ViT, while recall is only 0.50 and 0.45. The "
    "models are almost never wrong when they declare a module healthy, but they decline to declare "
    "roughly half of the genuinely healthy modules so. Because those 1,500 healthy images "
    "constitute half the test set, this single behaviour accounts for most of the shortfall in "
    "overall accuracy, and it explains why weighted precision is far higher, at 0.76 and 0.75, "
    "than accuracy. It is a direct and predictable consequence of the design decision documented "
    "in Section 3.3.",

    "[[FIG:fig_cm_cnn.png|ResNet-18 confusion matrix on the test set]]",

    "[[FIG:fig_cm_vit.png|ViT-Small confusion matrix on the test set]]",

    "4.5 Binary Fault Detection",

    "Collapsing the twelve classes into healthy and faulty separates the question of whether a "
    "model can detect a fault from the question of whether it can name one.",

    "[[TAB:binary|Binary healthy-versus-faulty detection performance]]",

    "Reframed this way, both models are strong detectors. ResNet-18 catches 98.8% of faults, "
    "missing only 18 of 1,500, and ViT-Small 98.7%, missing 19. This establishes that the modest "
    "twelve-class accuracy reflects confusion between fault types rather than failure to notice "
    "that something is wrong, which is a materially different and considerably more useful "
    "characterisation of the systems' capability.",

    "The cost is a high false-alarm rate: 753 false positives for the CNN and 824 for the ViT, "
    "roughly half of all healthy modules. For a screening tool that presents flagged images to a "
    "human reviewer this trade-off is arguably the correct one, since a missed fault may cause "
    "lost generation or a safety incident while a false alarm costs only review time. It "
    "nonetheless means neither model is deployable without supervision. A realistic deployment "
    "would require threshold calibration against the operator's actual cost ratio between missed "
    "faults and false alarms, which is a tunable property of the decision rule rather than a fixed "
    "property of the trained model.",

    "4.6 Statistical Significance",

    "[[TAB:mcnemar|McNemar's paired test on the two models' test-set predictions]]",

    "McNemar's test returns a chi-squared statistic of 14.91 with p = 0.0001, so the null "
    "hypothesis that the two models perform equivalently is rejected at any conventional "
    "significance level. The contingency table is informative beyond the p-value. The models agree "
    "on 2,232 of 3,000 images, being both correct on 1,395 and both wrong on 837, but disagree on "
    "768. The CNN is right where the ViT is wrong 438 times and the reverse 330 times. The two "
    "architectures therefore make substantially different errors rather than the CNN simply "
    "dominating, which suggests that an ensemble of the two could outperform either individually, "
    "a possibility noted in future work.",

    "One caveat must accompany this result wherever it is cited. McNemar's test establishes that "
    "these two trained models differ, not that the two architectures differ in general. Both were "
    "trained once, from a single random seed. Distinguishing an architectural effect from "
    "seed-to-seed variance would require repeated training runs and a report of mean and standard "
    "deviation. This is the single most significant methodological limitation of the project and "
    "is treated as such in Chapter 5.",

    "4.7 Explainability",

    "[[FIG:fig_gradcam.png|Grad-CAM overlays for both models on representative test images]]",

    "The Grad-CAM analysis addresses whether the models' predictions are grounded in genuine "
    "thermal evidence. For well-localised faults such as single-cell hot spots and diode "
    "activation, both models concentrate activation on the actual thermal anomaly rather than on "
    "the module frame or background, which provides qualitative grounds for trusting those "
    "predictions. This matters independently of accuracy: a model that achieved the same score by "
    "exploiting an incidental correlation would be far less likely to generalise to imagery from a "
    "different site or camera.",

    "For diffuse faults the two models behave differently. The CNN's activation tends to remain "
    "patchy and localised, while the ViT's spreads more broadly across the module. This is "
    "precisely the qualitative behaviour the transformer hypothesis predicted, and it is visible "
    "in the explanations. It simply did not translate into a quantitative advantage, which "
    "suggests that global attention is doing what it was expected to do but that the information "
    "it aggregates is too impoverished at this resolution for the aggregation to pay off.",

    "4.8 Assessment Against Objectives",

    "Objectives 1 through 7 were met in full. A suitable public dataset was identified and "
    "characterised; a reproducible pipeline handling severe imbalance was built; both "
    "architectures were implemented and fine-tuned under controlled conditions; evaluation used "
    "metrics appropriate to imbalanced data and was contextualised against a baseline; the "
    "difference between models was tested for statistical significance; and Grad-CAM confirmed "
    "that predictions rest on genuine thermal evidence. Objective 8, honest reporting of "
    "limitations, is addressed in Chapter 5. The one respect in which the work falls short of what "
    "would ideally be claimed is the single-seed limitation, which constrains the strength of the "
    "architectural conclusion.",
]

CH4_RELATED = [
    "[[TAB:related|Comparison against published results on photovoltaic infrared fault "
    "classification]]",

    "Placing these results alongside published work requires care, because the apparent gap "
    "between 61% here and the 92% to 99% reported elsewhere reflects differences in task and data "
    "rather than differences in method quality.",

    "Akram et al. [6] report approximately 99% on a binary defective-versus-non-defective task "
    "using private, higher-resolution imagery. The nearest comparable measurement from this "
    "project is the binary detection result of 74.3% accuracy at 98.8% recall. The remaining "
    "difference is attributable principally to image resolution and to the fact that their data "
    "were not subject to the same imbalance-driven false-alarm trade-off adopted here.",

    "Kellil et al. [7] report 92% to 98% across four to six classes on field imagery. Their "
    "taxonomy is substantially coarser: the twelve-class problem addressed here requires "
    "separating Hot-Spot from Hot-Spot-Multi and Diode from Diode-Multi, distinctions that a "
    "four-class scheme does not attempt and that account for a large share of the errors reported "
    "in Section 4.4.",

    "The directly comparable point of reference is Millendorf et al. [1], who report approximately "
    "62% accuracy with a ResNet-50 baseline on this same dataset and task. The 61.1% achieved here "
    "with a ResNet-18 is consistent with that figure while using a model of roughly a quarter the "
    "size, which suggests that performance on this benchmark is limited by the data rather than by "
    "model capacity. That convergence is itself a useful finding: it corroborates the published "
    "baseline independently and supports the interpretation, argued throughout this report, that "
    "the 24 by 40 pixel native resolution sets a ceiling that neither architecture nor scale "
    "overcomes.",

    "The contribution of this project relative to that prior work is therefore not a higher "
    "accuracy figure but a more complete characterisation of the same benchmark: a controlled and "
    "statistically tested comparison of convolutional and transformer architectures, a "
    "decomposition of error into detection and identification components, and an explainability "
    "analysis confirming that the learned behaviour is physically grounded.",
]

# --------------------------------------------------------------------------
# Chapter 5 - Conclusion
# --------------------------------------------------------------------------
CH5_CONC = [
    "This project set out to determine whether deep learning can perform fine-grained fault "
    "classification of photovoltaic modules from infrared thermographic imagery, and whether a "
    "Vision Transformer's global self-attention offers any advantage over a convolutional network "
    "on that task. Both questions were answered, though not in the direction anticipated.",

    "On the first question, the outcome is qualified but positive. Twelve-class classification "
    "reaches 61.1% accuracy and 0.578 macro-F1, which is modest in absolute terms and well short "
    "of unsupervised deployment. Set against a majority-class baseline of 0.056 macro-F1, however, "
    "it represents substantial learning across all twelve classes rather than exploitation of the "
    "dominant one. The clearer answer comes from the binary reframing: at 74.3% accuracy and 98.8% "
    "fault recall, the models are effective detectors that struggle to name what they have found. "
    "For the operational problem set out in Section 1.1, triaging survey imagery so that a human "
    "inspector examines a reduced subset, that capability profile is genuinely useful even though "
    "the twelve-class figure looks unimpressive in isolation.",

    "On the second question, the hypothesis was not supported. ResNet-18 outperformed ViT-Small on "
    "accuracy and macro-F1 while using half the parameters and running roughly twice as fast, and "
    "McNemar's test confirmed the difference is statistically significant at p = 0.0001. This is "
    "reported as a negative result rather than reframed. The most plausible explanation is the "
    "dataset's 24 by 40 pixel native resolution: a Vision Transformer's advantage derives from "
    "relating spatially distant image regions, and at this resolution a large proportion of the "
    "patches it reasons over contain interpolated rather than measured values. The convolutional "
    "network's strong local inductive bias is better matched to this regime, which is consistent "
    "with the wider finding in the transformer literature [3][16][17] that these models require "
    "either substantial data or heavy regularisation to compete.",

    "The Grad-CAM analysis supports rather than merely decorates that conclusion. The "
    "transformer's attention did spread more broadly across diffuse faults, exactly as "
    "hypothesised; the mechanism behaved as expected, but the information it aggregated was too "
    "impoverished for the aggregation to yield an advantage. This distinction, between a mechanism "
    "failing and a mechanism succeeding on inadequate input, is the more useful finding for "
    "anyone selecting an architecture for low-resolution thermal data.",

    "Three further contributions are worth recording. The decomposition of error into detection "
    "and identification components shows that almost all twelve-class error is confusion between "
    "fault types rather than missed faults, which changes how such a system should be deployed and "
    "evaluated. The explicit treatment of class imbalance, and the honest accounting of its cost "
    "in false alarms, demonstrates that the healthy-class recall collapse is a designed trade-off "
    "rather than a defect. And the re-scoping of the project away from an unverifiable dataset "
    "towards a public benchmark, documented in Section 1.4, ensures the results are reproducible "
    "and independently comparable.",

    "The principal limitations are stated plainly. All results derive from a single training seed, "
    "so the architectural comparison, though statistically significant for these two trained "
    "models, cannot fully separate an architectural effect from seed variance. Both models overfit "
    "the training data substantially. The false-alarm rate of roughly 50% on healthy modules "
    "precludes unsupervised deployment. Grad-CAM on a transformer is an approximation. And the "
    "single-modality data means no electrical measurement was available to disambiguate faults "
    "that are thermally similar. These constraints bound what the project can claim, and they "
    "shape the future work set out below.",
]

CH5_FUTURE = [
    "Six directions follow from the limitations identified above, ordered by the ratio of expected "
    "value to effort required.",

    "Multi-seed training. Repeating both training runs across at least three random seeds and "
    "reporting mean and standard deviation would remove the single most significant methodological "
    "limitation of this work. Only with that evidence can the CNN's advantage be attributed to "
    "the architecture rather than to a favourable initialisation. This requires no new data and no "
    "new code beyond a loop, and is the first thing that should be done.",

    "Threshold calibration. The false-alarm rate is a property of the decision rule, not of the "
    "learned representation. Sweeping the decision threshold on the binary detection task and "
    "reporting a precision-recall curve would let an operator select an operating point matched to "
    "their own cost ratio between a missed fault and a review of a false alarm, rather than "
    "inheriting the implicit ratio imposed by the class weighting used here.",

    "Hierarchical transformer architectures. The Swin Transformer [18] and similar designs "
    "reintroduce a locality bias through windowed attention while retaining the capacity to model "
    "longer-range relationships. If the interpretation advanced in this report is correct, that "
    "the transformer's difficulty is the absence of local bias at low resolution, then such an "
    "architecture should recover much of the lost ground. This is a direct test of the project's "
    "central explanation rather than merely another model to try.",

    "Transformer-native explainability. Attention rollout [8] and the relevance-propagation method "
    "of Chefer et al. [5] are better founded for transformers than the reshape-transform "
    "approximation used here. Comparing them against the present Grad-CAM output would establish "
    "how much the approximation distorts the transformer's explanations, which bears directly on "
    "how much weight the qualitative comparison in Section 4.7 can carry.",

    "Higher-resolution imagery. Every finding in this report points to native resolution as the "
    "binding constraint. Acquiring or generating a dataset with meaningfully higher native "
    "resolution and repeating the comparison would test that interpretation directly, and would "
    "establish whether the transformer's disadvantage reverses once there is genuine spatial "
    "detail to attend to.",

    "Multi-modal fusion. The original project brief envisaged combining thermal imagery with "
    "current-voltage curve measurements, a direction abandoned when the proposed dataset could not "
    "be verified to exist. The rationale remains sound: several of the classes confused most often "
    "here, particularly Offline-Module against diffuse thermal faults, are trivially separable "
    "from electrical data, since an offline module produces no current at all. Constructing such a "
    "paired dataset would be a substantial undertaking requiring access to an operating site, but "
    "it addresses a failure mode that no amount of work on the imagery alone can resolve.",
]

CH5_REFLECT = [
    "Several aspects of the project went well. Framing the work as a controlled comparison rather "
    "than as an attempt to maximise a single accuracy figure proved to be the most valuable "
    "decision made, because it meant the project produced a defensible finding even though the "
    "hypothesis was not supported. Had success been defined as beating a target accuracy, the work "
    "would have been judged a failure; defined as answering a question, it succeeded. Building the "
    "layered evaluation, with a baseline, per-class analysis, a binary reframing and a "
    "significance test, rather than reporting accuracy alone, similarly turned an unremarkable "
    "headline number into an interpretable result.",

    "The handling of the unverifiable dataset in the original brief was the most difficult "
    "judgement of the project. Discovering partway through that a source named in the brief could "
    "not be located created real pressure to proceed on the assumption that it existed and would "
    "be found later. Re-scoping the project around a verifiable public dataset cost time and "
    "removed the multi-modal component that had been a distinguishing feature of the original "
    "proposal. It was nonetheless the only defensible course, and documenting the decision rather "
    "than quietly omitting it is, in retrospect, one of the stronger aspects of the work.",

    "Two things would be done differently. Multi-seed training should have been planned into the "
    "schedule from the outset rather than identified as future work; the additional compute would "
    "have been a few hours and it would have removed the project's principal methodological "
    "weakness. Second, the exploratory analysis established the 24 by 40 pixel resolution at the "
    "very start, but its significance was not fully appreciated until the results were in. Had "
    "that implication been reasoned through earlier, the experimental design might have included a "
    "resolution ablation, training both models at several input scales, which would have tested "
    "the project's central explanation directly rather than leaving it as the most plausible "
    "interpretation of a negative result.",

    "Time management under a compressed schedule shaped the work in ways worth acknowledging. "
    "Prioritising a complete, executed and reproducible pipeline over a wider sweep of "
    "architectures was the right call, since a narrow result that is fully verified is more "
    "valuable than a broad one that is partially complete. The cost was that promising avenues, "
    "particularly the hierarchical transformer comparison, could only be identified rather than "
    "pursued.",

    "The most substantial thing learned from the project is methodological rather than technical. "
    "A negative result, properly controlled and honestly reported, carries real informational "
    "value: knowing that Vision Transformers do not help at this resolution, and understanding why "
    "not, is useful to anyone facing the same design decision. The temptation to present such an "
    "outcome as a shortfall, or to search for a framing under which the preferred hypothesis "
    "appears vindicated, is considerable, and resisting it is a large part of what distinguishes "
    "research from advocacy.",
]

# --------------------------------------------------------------------------
# References - IEEE style, as required by the template
# --------------------------------------------------------------------------
REFERENCES = [
    "[1] M. Millendorf, E. Obropta, and N. Vadhavkar, \"Infrared solar module dataset for anomaly "
    "detection,\" in Proc. ICLR Workshop on AI for Earth Sciences, 2020.",

    "[2] K. He, X. Zhang, S. Ren, and J. Sun, \"Deep residual learning for image recognition,\" in "
    "Proc. IEEE Conf. Computer Vision and Pattern Recognition (CVPR), 2016, pp. 770-778.",

    "[3] A. Dosovitskiy et al., \"An image is worth 16x16 words: Transformers for image "
    "recognition at scale,\" in Proc. Int. Conf. Learning Representations (ICLR), 2021.",

    "[4] R. R. Selvaraju, M. Cogswell, A. Das, R. Vedantam, D. Parikh, and D. Batra, \"Grad-CAM: "
    "Visual explanations from deep networks via gradient-based localization,\" in Proc. IEEE Int. "
    "Conf. Computer Vision (ICCV), 2017, pp. 618-626.",

    "[5] H. Chefer, S. Gur, and L. Wolf, \"Transformer interpretability beyond attention "
    "visualization,\" in Proc. IEEE/CVF Conf. Computer Vision and Pattern Recognition (CVPR), "
    "2021, pp. 782-791.",

    "[6] M. W. Akram et al., \"Automatic detection of photovoltaic module defects in infrared "
    "images with isolated and develop-model transfer deep learning,\" Solar Energy, vol. 198, pp. "
    "175-186, 2020.",

    "[7] N. Kellil, A. Aissat, and A. Mellit, \"Fault diagnosis of photovoltaic modules using deep "
    "neural networks and infrared images under Algerian climatic conditions,\" Energy, vol. 263, "
    "art. no. 125902, 2023.",

    "[8] S. Abnar and W. Zuidema, \"Quantifying attention flow in transformers,\" in Proc. 58th "
    "Annu. Meeting of the Association for Computational Linguistics (ACL), 2020, pp. 4190-4197.",

    "[9] I. Loshchilov and F. Hutter, \"Decoupled weight decay regularization,\" in Proc. Int. "
    "Conf. Learning Representations (ICLR), 2019.",

    "[10] I. Loshchilov and F. Hutter, \"SGDR: Stochastic gradient descent with warm restarts,\" "
    "in Proc. Int. Conf. Learning Representations (ICLR), 2017.",

    "[11] J. Deng, W. Dong, R. Socher, L.-J. Li, K. Li, and L. Fei-Fei, \"ImageNet: A large-scale "
    "hierarchical image database,\" in Proc. IEEE Conf. Computer Vision and Pattern Recognition "
    "(CVPR), 2009, pp. 248-255.",

    "[12] A. Paszke et al., \"PyTorch: An imperative style, high-performance deep learning "
    "library,\" in Advances in Neural Information Processing Systems (NeurIPS), vol. 32, 2019.",

    "[13] R. Wightman, \"PyTorch image models (timm),\" GitHub repository, 2019. [Online]. "
    "Available: https://github.com/huggingface/pytorch-image-models",

    "[14] Q. McNemar, \"Note on the sampling error of the difference between correlated "
    "proportions or percentages,\" Psychometrika, vol. 12, no. 2, pp. 153-157, 1947.",

    "[15] F. Pedregosa et al., \"Scikit-learn: Machine learning in Python,\" Journal of Machine "
    "Learning Research, vol. 12, pp. 2825-2830, 2011.",

    "[16] H. Touvron, M. Cord, M. Douze, F. Massa, A. Sablayrolles, and H. Jegou, \"Training "
    "data-efficient image transformers and distillation through attention,\" in Proc. Int. Conf. "
    "Machine Learning (ICML), 2021, pp. 10347-10357.",

    "[17] A. Steiner, A. Kolesnikov, X. Zhai, R. Wightman, J. Uszkoreit, and L. Beyer, \"How to "
    "train your ViT? Data, augmentation, and regularization in vision transformers,\" Transactions "
    "on Machine Learning Research, 2022.",

    "[18] Z. Liu et al., \"Swin Transformer: Hierarchical vision transformer using shifted "
    "windows,\" in Proc. IEEE/CVF Int. Conf. Computer Vision (ICCV), 2021, pp. 10012-10022.",

    "[19] J. A. Tsanakas, L. Ha, and C. Buerhop, \"Faults and infrared thermographic diagnosis in "
    "operating c-Si photovoltaic modules: A review of research and future challenges,\" Renewable "
    "and Sustainable Energy Reviews, vol. 62, pp. 695-709, 2016.",

    "[20] Photovoltaic (PV) Systems - Requirements for Testing, Documentation and Maintenance - "
    "Part 3: Photovoltaic Modules and Plants - Outdoor Infrared Thermography, IEC Standard "
    "62446-3, 2017.",

    "[21] M. Buda, A. Maki, and M. A. Mazurowski, \"A systematic study of the class imbalance "
    "problem in convolutional neural networks,\" Neural Networks, vol. 106, pp. 249-259, 2018.",

    "[22] T. G. Dietterich, \"Approximate statistical tests for comparing supervised "
    "classification learning algorithms,\" Neural Computation, vol. 10, no. 7, pp. 1895-1923, "
    "1998.",
]

# --------------------------------------------------------------------------
# Appendices
# --------------------------------------------------------------------------
APPENDICES = {
    'Appendix A: Project Proposal': [
        "The approved project proposal is included as a separate document submitted alongside this "
        "report. Note that the proposal described a multi-modal dataset pairing thermal imagery "
        "with current-voltage curve measurements. That dataset could not subsequently be verified "
        "to exist, and the resulting change of scope is documented in Section 1.4 and revisited in "
        "Section 5.2.",
    ],
    'Appendix B: Project Management': [
        "Evidence of the project management approach and tooling used, including the task board and "
        "the milestone schedule, is included as a separate document submitted alongside this "
        "report.",
    ],
    'Appendix C: Artefact/Dataset': [
        "The complete implementation is contained in a single Jupyter notebook, "
        "PV_Fault_Detection_CNN_vs_ViT.ipynb, submitted alongside this report with all cell outputs "
        "preserved. The notebook executes end to end on a GPU runtime and downloads the dataset "
        "directly from its public repository, so no manual data preparation is required. On "
        "completion it exports the trained weights for both architectures, resnet18_pv.pt and "
        "vit_small_pv.pt, together with model_comparison.csv containing the results table.",

        "The dataset used is the public InfraredSolarModules dataset, available at "
        "https://github.com/RaptorMaps/InfraredSolarModules",

        "The execution environment used to produce the reported results is recorded in Table 9.",
    ],
    'Appendix D: Screencast': [
        "A link to the recorded demonstration of the artefact is provided with the submission.",
    ],
}
