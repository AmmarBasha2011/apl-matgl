"""مولّد تلقائياً — مكتبة matgl لـ APL.

مكتبة matgl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية matgl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MATGL_FUNCS = {
    "ماتجل_إعداد_امسح_ذاكرة_مؤقتة": "matgl.config.clear_cache",
    "ماتجل_ابس_بيس_بوتينتيال": "matgl.apps.pes.Potential",
    "ماتجل_ابس_بيس_بوتينتيال_فوروارد": "matgl.apps.pes.Potential.forward",
    "ماتجل_بيانات_ترانسفورمير_ترانسفورمير": "matgl.data.transformer.Transformer",
    "ماتجل_بيانات_ترانسفورمير_ترانسفورمير_ترانسفورم": "matgl.data.transformer.Transformer.transform",
    "ماتجل_بيانات_ترانسفورمير_ترانسفورمير_ينفيرس_ترانسفورم": "matgl.data.transformer.Transformer.inverse_transform",
    "ماتجل_بيانات_ترانسفورمير_سجل_ترانسفورمير": "matgl.data.transformer.LogTransformer",
    "ماتجل_بيانات_ترانسفورمير_سجل_ترانسفورمير_ترانسفورم": "matgl.data.transformer.LogTransformer.transform",
    "ماتجل_بيانات_ترانسفورمير_سجل_ترانسفورمير_ينفيرس_ترانسفورم": "matgl.data.transformer.LogTransformer.inverse_transform",
    "ماتجل_بيانات_ترانسفورمير_نورماليزير": "matgl.data.transformer.Normalizer",
    "ماتجل_بيانات_ترانسفورمير_نورماليزير_ترانسفورم": "matgl.data.transformer.Normalizer.transform",
    "ماتجل_بيانات_ترانسفورمير_نورماليزير_فروم_بيانات": "matgl.data.transformer.Normalizer.from_data",
    "ماتجل_بيانات_ترانسفورمير_نورماليزير_ينفيرس_ترانسفورم": "matgl.data.transformer.Normalizer.inverse_transform",
    "ماتجل_جراف_بيانات_MGL_بيانات_لودير": "matgl.graph.data.MGLDataLoader",
    "ماتجل_جراف_بيانات_MGL_بيانات_مودول": "matgl.graph.data.MGLDataModule",
    "ماتجل_جراف_بيانات_MGL_بيانات_مودول_بريديكت_داتالودير": "matgl.graph.data.MGLDataModule.predict_dataloader",
    "ماتجل_جراف_بيانات_MGL_بيانات_مودول_ترين_داتالودير": "matgl.graph.data.MGLDataModule.train_dataloader",
    "ماتجل_جراف_بيانات_MGL_بيانات_مودول_تيست_داتالودير": "matgl.graph.data.MGLDataModule.test_dataloader",
    "ماتجل_جراف_بيانات_MGL_بيانات_مودول_سيتوب": "matgl.graph.data.MGLDataModule.setup",
    "ماتجل_جراف_بيانات_MGL_بيانات_مودول_فال_داتالودير": "matgl.graph.data.MGLDataModule.val_dataloader",
    "ماتجل_جراف_بيانات_MGL_داتاسيت": "matgl.graph.data.MGLDataset",
    "ماتجل_جراف_بيانات_MGL_داتاسيت_بروسيس": "matgl.graph.data.MGLDataset.process",
    "ماتجل_جراف_بيانات_MGL_داتاسيت_حمّل": "matgl.graph.data.MGLDataset.load",
    "ماتجل_جراف_بيانات_MGL_داتاسيت_ساف": "matgl.graph.data.MGLDataset.save",
    "ماتجل_جراف_بيانات_MGL_داتاسيت_يملك_ذاكرة_مؤقتة": "matgl.graph.data.MGLDataset.has_cache",
    "ماتجل_جراف_بيانات_MGL_ديسك_داتاسيت": "matgl.graph.data.MGLDiskDataset",
    "ماتجل_جراف_بيانات_MGL_ديسك_داتاسيت_شارد_ينديسيس": "matgl.graph.data.MGLDiskDataset.shard_indices",
    "ماتجل_جراف_بيانات_اكتب_مجل_شاردس": "matgl.graph.data.write_mgl_shards",
    "ماتجل_جراف_بيانات_شارد_باتش_سامبلير": "matgl.graph.data.ShardBatchSampler",
    "ماتجل_جراف_بيانات_شارد_باتش_سامبلير_ضبط_يبوتش": "matgl.graph.data.ShardBatchSampler.set_epoch",
    "ماتجل_جراف_بيانات_قسّم_داتاسيت": "matgl.graph.data.split_dataset",
    "ماتجل_جراف_بيانات_كولات_فن_بيس": "matgl.graph.data.collate_fn_pes",
    "ماتجل_جراف_بيانات_كولات_فن_جراف": "matgl.graph.data.collate_fn_graph",
    "ماتجل_جراف_بيانات_ينسور_باتش_اتريبوت": "matgl.graph.data.ensure_batch_attribute",
    "ماتجل_جراف_كونفيرتيرس_جراف_كونفيرتير": "matgl.graph.converters.GraphConverter",
    "ماتجل_جراف_كونفيرتيرس_جراف_كونفيرتير_جلب_جراف": "matgl.graph.converters.GraphConverter.get_graph",
    "ماتجل_جراف_كونفيرتيرس_جراف_كونفيرتير_جلب_جراف_فروم_بروسيسيد_ستروكتور": "matgl.graph.converters.GraphConverter.get_graph_from_processed_structure",
    "ماتجل_جلب_بيست_ديفيك": "matgl.get_best_device",
    "ماتجل_ضبط_افتراضي_دتيب": "matgl.set_default_dtype",
    "ماتجل_ضبط_باكيند": "matgl.set_backend",
    "ماتجل_كلي_إنشاء_لامبس_موديل": "matgl.cli.create_lammps_model",
    "ماتجل_كلي_اقرأ_فراميس": "matgl.cli.read_frames",
    "ماتجل_كلي_امسح_ذاكرة_مؤقتة": "matgl.cli.clear_cache",
    "ماتجل_كلي_بريديكت_ستروكتور": "matgl.cli.predict_structure",
    "ماتجل_كلي_بويلد_بارسير": "matgl.cli.build_parser",
    "ماتجل_كلي_ترين_بوتينتيال": "matgl.cli.train_potential",
    "ماتجل_كلي_ريلاكس_ستروكتور": "matgl.cli.relax_structure",
    "ماتجل_كلي_موليكولار_ديناميكس": "matgl.cli.molecular_dynamics",
    "ماتجل_كلي_مين": "matgl.cli.main",
    "ماتجل_كلي_يفالوات_بوتينتيال": "matgl.cli.evaluate_potential",
    "ماتجل_وتيلس_ترينينج_MGL_بوتينتيال_ترينير": "matgl.utils.training.MGLPotentialTrainer",
    "ماتجل_وتيلس_ترينينج_MGL_بوتينتيال_ترينير_فيت": "matgl.utils.training.MGLPotentialTrainer.fit",
    "ماتجل_وتيلس_ترينينج_MGL_داتاسيت_لودير": "matgl.utils.training.MGLDatasetLoader",
    "ماتجل_وتيلس_ترينينج_MGL_داتاسيت_لودير_فروم_جسون": "matgl.utils.training.MGLDatasetLoader.from_json",
    "ماتجل_وتيلس_ترينينج_MGL_داتاسيت_لودير_فروم_يكستكسيز": "matgl.utils.training.MGLDatasetLoader.from_extxyz",
    "ماتجل_وتيلس_ترينينج_MGL_داتاسيت_لودير_ماتبيس_داتاسيت": "matgl.utils.training.MGLDatasetLoader.matpes_dataset",
    "ماتجل_وتيلس_ترينينج_MGL_داتاسيت_لودير_ماتبيس_يليمينت_ريفس": "matgl.utils.training.MGLDatasetLoader.matpes_element_refs",
    "ماتجل_وتيلس_ترينينج_بوتينتيال_ليغتنينج_مودول": "matgl.utils.training.PotentialLightningModule",
    "ماتجل_وتيلس_ترينينج_بوتينتيال_ليغتنينج_مودول_ترينينج_ستيب": "matgl.utils.training.PotentialLightningModule.training_step",
    "ماتجل_وتيلس_ترينينج_بوتينتيال_ليغتنينج_مودول_ستيب": "matgl.utils.training.PotentialLightningModule.step",
    "ماتجل_وتيلس_ترينينج_بوتينتيال_ليغتنينج_مودول_عند_حمّل_تشيكبوينت": "matgl.utils.training.PotentialLightningModule.on_load_checkpoint",
    "ماتجل_وتيلس_ترينينج_بوتينتيال_ليغتنينج_مودول_فاليداتيون_ستيب": "matgl.utils.training.PotentialLightningModule.validation_step",
    "ماتجل_وتيلس_ترينينج_بوتينتيال_ليغتنينج_مودول_فوروارد": "matgl.utils.training.PotentialLightningModule.forward",
    "ماتجل_وتيلس_ترينينج_بوتينتيال_ليغتنينج_مودول_لوس_فن": "matgl.utils.training.PotentialLightningModule.loss_fn",
    "ماتجل_وتيلس_ترينينج_فيت_يليمينت_ريفس": "matgl.utils.training.fit_element_refs",
    "ماتجل_وتيلس_ترينينج_كسافير_ينيت": "matgl.utils.training.xavier_init",
    "ماتجل_وتيلس_ترينينج_ماتجل_ليغتنينج_مودول_ميكسين": "matgl.utils.training.MatglLightningModuleMixin",
    "ماتجل_وتيلس_ترينينج_ماتجل_ليغتنينج_مودول_ميكسين_بريديكت_ستيب": "matgl.utils.training.MatglLightningModuleMixin.predict_step",
    "ماتجل_وتيلس_ترينينج_ماتجل_ليغتنينج_مودول_ميكسين_ترينينج_ستيب": "matgl.utils.training.MatglLightningModuleMixin.training_step",
    "ماتجل_وتيلس_ترينينج_ماتجل_ليغتنينج_مودول_ميكسين_تيست_ستيب": "matgl.utils.training.MatglLightningModuleMixin.test_step",
    "ماتجل_وتيلس_ترينينج_ماتجل_ليغتنينج_مودول_ميكسين_عند_تيست_موديل_يفال": "matgl.utils.training.MatglLightningModuleMixin.on_test_model_eval",
    "ماتجل_وتيلس_ترينينج_ماتجل_ليغتنينج_مودول_ميكسين_فاليداتيون_ستيب": "matgl.utils.training.MatglLightningModuleMixin.validation_step",
    "ماتجل_وتيلس_ترينينج_ماتجل_ليغتنينج_مودول_ميكسين_كونفيجور_وبتيميزيرس": "matgl.utils.training.MatglLightningModuleMixin.configure_optimizers",
    "ماتجل_وتيلس_ترينينج_ماتجل_ليغتنينج_مودول_ميكسين_وبتيميزير_زيرو_جراد": "matgl.utils.training.MatglLightningModuleMixin.optimizer_zero_grad",
    "ماتجل_وتيلس_ترينينج_موديل_ليغتنينج_مودول": "matgl.utils.training.ModelLightningModule",
    "ماتجل_وتيلس_ترينينج_موديل_ليغتنينج_مودول_ستيب": "matgl.utils.training.ModelLightningModule.step",
    "ماتجل_وتيلس_ترينينج_موديل_ليغتنينج_مودول_فوروارد": "matgl.utils.training.ModelLightningModule.forward",
    "ماتجل_وتيلس_ترينينج_موديل_ليغتنينج_مودول_لوس_فن": "matgl.utils.training.ModelLightningModule.loss_fn",
    "ماتجل_وتيلس_سو_3_راوند_كمب": "matgl.utils.so3.round_cmp",
    "ماتجل_وتيلس_سو_3_سبارسيفي_كليبستش_جوردون": "matgl.utils.so3.sparsify_clebsch_gordon",
    "ماتجل_وتيلس_كالباكس_أضف_عينة_ينديسيس": "matgl.utils.callbacks.add_sample_indices",
    "ماتجل_وتيلس_كالباكس_بريديكتيون_لوجير": "matgl.utils.callbacks.PredictionLogger",
    "ماتجل_وتيلس_كالباكس_بريديكتيون_لوجير_عند_ترين_باتش_نهاية": "matgl.utils.callbacks.PredictionLogger.on_train_batch_end",
    "ماتجل_وتيلس_كالباكس_بريديكتيون_لوجير_عند_ترين_يبوتش_بدء": "matgl.utils.callbacks.PredictionLogger.on_train_epoch_start",
    "ماتجل_وتيلس_كالباكس_بريديكتيون_لوجير_عند_ترين_يبوتش_نهاية": "matgl.utils.callbacks.PredictionLogger.on_train_epoch_end",
    "ماتجل_وتيلس_كالباكس_بريديكتيون_لوجير_عند_فاليداتيون_باتش_نهاية": "matgl.utils.callbacks.PredictionLogger.on_validation_batch_end",
    "ماتجل_وتيلس_كالباكس_بريديكتيون_لوجير_عند_فاليداتيون_يبوتش_بدء": "matgl.utils.callbacks.PredictionLogger.on_validation_epoch_start",
    "ماتجل_وتيلس_كالباكس_بريديكتيون_لوجير_عند_فاليداتيون_يبوتش_نهاية": "matgl.utils.callbacks.PredictionLogger.on_validation_epoch_end",
    "ماتجل_وتيلس_كوتوف_كثير_حدود_كوتوف": "matgl.utils.cutoff.polynomial_cutoff",
    "ماتجل_وتيلس_كوتوف_كوسين_كوتوف": "matgl.utils.cutoff.cosine_cutoff",
    "ماتجل_وتيلس_ماثس_برودكاست": "matgl.utils.maths.broadcast",
    "ماتجل_وتيلس_ماثس_بينوم": "matgl.utils.maths.binom",
    "ماتجل_وتيلس_ماثس_تينسور_نورم": "matgl.utils.maths.tensor_norm",
    "ماتجل_وتيلس_ماثس_جديد_راديال_تينسور": "matgl.utils.maths.new_radial_tensor",
    "ماتجل_وتيلس_ماثس_جلب_سيجمينت_ينديسيس_فروم_ن": "matgl.utils.maths.get_segment_indices_from_n",
    "ماتجل_وتيلس_ماثس_جلب_مدى_ينديسيس_فروم_ن": "matgl.utils.maths.get_range_indices_from_n",
    "ماتجل_وتيلس_ماثس_ديكومبوس_تينسور": "matgl.utils.maths.decompose_tensor",
    "ماتجل_وتيلس_ماثس_سكاتير_أضف": "matgl.utils.maths.scatter_add",
    "ماتجل_وتيلس_ماثس_سكاتير_متوسط": "matgl.utils.maths.scatter_mean",
    "ماتجل_وتيلس_ماثس_سكاتير_مجموع": "matgl.utils.maths.scatter_sum",
    "ماتجل_وتيلس_ماثس_فيكتور_إلى_سكيوتينسور": "matgl.utils.maths.vector_to_skewtensor",
    "ماتجل_وتيلس_ماثس_فيكتور_إلى_سيمتينسور": "matgl.utils.maths.vector_to_symtensor",
    "ماتجل_وتيلس_ماثس_كرر_ويث_ن": "matgl.utils.maths.repeat_with_n",
    "ماتجل_وتيلس_ماثس_ونسورتيد_سيجمينت_فراكتيون": "matgl.utils.maths.unsorted_segment_fraction",
    "ماتجل_وتيلس_ونسيرتينتي_MC_دروباوت_غلاف": "matgl.utils.uncertainty.MCDropoutWrapper",
    "ماتجل_وتيلس_ونسيرتينتي_MC_دروباوت_غلاف_بريديكت_ونسيرتينتي": "matgl.utils.uncertainty.MCDropoutWrapper.predict_uncertainty",
    "ماتجل_وتيلس_يو_IO_ميكس_ين": "matgl.utils.io.IOMixIn",
    "ماتجل_وتيلس_يو_IO_ميكس_ين_بوش_إلى_هوب": "matgl.utils.io.IOMixIn.push_to_hub",
    "ماتجل_وتيلس_يو_IO_ميكس_ين_حمّل": "matgl.utils.io.IOMixIn.load",
    "ماتجل_وتيلس_يو_IO_ميكس_ين_ساف": "matgl.utils.io.IOMixIn.save",
    "ماتجل_وتيلس_يو_IO_ميكس_ين_ساف_ارجس": "matgl.utils.io.IOMixIn.save_args",
    "ماتجل_وتيلس_يو_IO_ميكس_ين_فروم_بريترينيد": "matgl.utils.io.IOMixIn.from_pretrained",
    "ماتجل_وتيلس_يو_جلب_افيلابل_بريترينيد_موديلس": "matgl.utils.io.get_available_pretrained_models",
    "ماتجل_وتيلس_يو_حمّل_موديل": "matgl.utils.io.load_model",
    "ماتجل_يكست_اس_M_3_G_نيت_كالكولاتور": "matgl.ext.ase.M3GNetCalculator",
    "ماتجل_يكست_اس_PES_كالكولاتور": "matgl.ext.ase.PESCalculator",
    "ماتجل_يكست_اس_PES_كالكولاتور_كالكولات": "matgl.ext.ase.PESCalculator.calculate",
    "ماتجل_يكست_اس_اتومس_2_جراف": "matgl.ext.ase.Atoms2Graph",
    "ماتجل_يكست_اس_اتومس_2_جراف_جلب_جراف": "matgl.ext.ase.Atoms2Graph.get_graph",
    "ماتجل_يكست_اس_تراجيكتوري_وبسيرفير": "matgl.ext.ase.TrajectoryObserver",
    "ماتجل_يكست_اس_تراجيكتوري_وبسيرفير_اس_بانداس": "matgl.ext.ase.TrajectoryObserver.as_pandas",
    "ماتجل_يكست_اس_تراجيكتوري_وبسيرفير_ساف": "matgl.ext.ase.TrajectoryObserver.save",
    "ماتجل_يكست_اس_ريلاكسير": "matgl.ext.ase.Relaxer",
    "ماتجل_يكست_اس_ريلاكسير_ريلاكس": "matgl.ext.ase.Relaxer.relax",
    "ماتجل_يكست_اس_موليكولار_ديناميكس": "matgl.ext.ase.MolecularDynamics",
    "ماتجل_يكست_اس_موليكولار_ديناميكس_شغّل": "matgl.ext.ase.MolecularDynamics.run",
    "ماتجل_يكست_اس_موليكولار_ديناميكس_ضبط_اتومس": "matgl.ext.ase.MolecularDynamics.set_atoms",
    "ماتجل_يكست_اس_موليكولار_ديناميكس_وبير_تريانجولار_سيل": "matgl.ext.ase.MolecularDynamics.upper_triangular_cell",
    "ماتجل_يكست_اس_وبتيميزيرس": "matgl.ext.ase.OPTIMIZERS",
    "ماتجل_يكست_التشمتك_تينسور_نيت_غلاف": "matgl.ext.alchmtk.TensorNetWrapper",
    "ماتجل_يكست_التشمتك_تينسور_نيت_غلاف_ادابت_اوتبوت": "matgl.ext.alchmtk.TensorNetWrapper.adapt_output",
    "ماتجل_يكست_التشمتك_تينسور_نيت_غلاف_ادابت_ينبوت": "matgl.ext.alchmtk.TensorNetWrapper.adapt_input",
    "ماتجل_يكست_التشمتك_تينسور_نيت_غلاف_فروم_بوتينتيال": "matgl.ext.alchmtk.TensorNetWrapper.from_potential",
    "ماتجل_يكست_التشمتك_تينسور_نيت_غلاف_فوروارد": "matgl.ext.alchmtk.TensorNetWrapper.forward",
    "ماتجل_يكست_التشمتك_تينسور_نيت_غلاف_كومبوت_يمبيدينجس": "matgl.ext.alchmtk.TensorNetWrapper.compute_embeddings",
    "ماتجل_يكست_التشمتك_تينسور_نيت_غلاف_يكسبورت_موديل": "matgl.ext.alchmtk.TensorNetWrapper.export_model",
    "ماتجل_يكست_بيماتجين_جلب_يليمينت_قائمة": "matgl.ext.pymatgen.get_element_list",
    "ماتجل_يكست_بيماتجين_ستروكتور_2_جراف": "matgl.ext.pymatgen.Structure2Graph",
    "ماتجل_يكست_بيماتجين_ستروكتور_2_جراف_جلب_جراف": "matgl.ext.pymatgen.Structure2Graph.get_graph",
    "ماتجل_يكست_بيماتجين_موليكول_2_جراف": "matgl.ext.pymatgen.Molecule2Graph",
    "ماتجل_يكست_بيماتجين_موليكول_2_جراف_جلب_جراف": "matgl.ext.pymatgen.Molecule2Graph.get_graph",
    "ماتجل_يكست_لامبس_لامبس_مات_GL_موديل": "matgl.ext.lammps.LAMMPSMatGLModel",
    "ماتجل_يكست_لامبس_لامبس_مات_GL_موديل_فوروارد": "matgl.ext.lammps.LAMMPSMatGLModel.forward",
    "ماتجل_يكست_لامبس_يكسبورت_لامبس_موديل": "matgl.ext.lammps.export_lammps_model",
}

MATGL_CONSTS = {
    "ماتجل_ابس_بيس_EV_PER_ANG3_TO_GPA": "matgl.apps.pes.EV_PER_ANG3_TO_GPA",
    "ماتجل_ابس_بيس_TYPE_تشيكينج": "matgl.apps.pes.TYPE_CHECKING",
    "ماتجل_جراف_بيانات_LARGE_DATA_فورمات_فيرسيون": "matgl.graph.data.LARGE_DATA_FORMAT_VERSION",
    "ماتجل_جراف_بيانات_TYPE_تشيكينج": "matgl.graph.data.TYPE_CHECKING",
    "ماتجل_كلي_TYPE_تشيكينج": "matgl.cli.TYPE_CHECKING",
    "ماتجل_وتيلس_ترينينج_EV_PER_ANG3_TO_GPA": "matgl.utils.training.EV_PER_ANG3_TO_GPA",
    "ماتجل_وتيلس_ترينينج_HF_ماتبيس_REPO_ID": "matgl.utils.training.HF_MATPES_REPO_ID",
    "ماتجل_وتيلس_ترينينج_TYPE_تشيكينج": "matgl.utils.training.TYPE_CHECKING",
    "ماتجل_وتيلس_كالباكس_TYPE_تشيكينج": "matgl.utils.callbacks.TYPE_CHECKING",
    "ماتجل_وتيلس_كونستانتس_EV_PER_ANG3_TO_GPA": "matgl.utils.constants.EV_PER_ANG3_TO_GPA",
    "ماتجل_وتيلس_كونستانتس_كاولومب_كونستانت": "matgl.utils.constants.COULOMB_CONSTANT",
    "ماتجل_وتيلس_ونسيرتينتي_TYPE_تشيكينج": "matgl.utils.uncertainty.TYPE_CHECKING",
    "ماتجل_وتيلس_يو_HF_MATGL_ORG": "matgl.utils.io.HF_MATGL_ORG",
    "ماتجل_يكست_اس_TYPE_تشيكينج": "matgl.ext.ase.TYPE_CHECKING",
    "ماتجل_يكست_التشمتك_TYPE_تشيكينج": "matgl.ext.alchmtk.TYPE_CHECKING",
    "ماتجل_يكست_بيماتجين_TYPE_تشيكينج": "matgl.ext.pymatgen.TYPE_CHECKING",
    "ماتجل_يكست_لامبس_TYPE_تشيكينج": "matgl.ext.lammps.TYPE_CHECKING",
}

IMPORT_MODULES = ['matgl', 'matgl.apps.pes', 'matgl.cli', 'matgl.config', 'matgl.data.transformer', 'matgl.ext.alchmtk', 'matgl.ext.ase', 'matgl.ext.lammps', 'matgl.ext.pymatgen', 'matgl.graph.converters', 'matgl.graph.data', 'matgl.utils.callbacks', 'matgl.utils.constants', 'matgl.utils.cutoff', 'matgl.utils.io', 'matgl.utils.maths', 'matgl.utils.so3', 'matgl.utils.training', 'matgl.utils.uncertainty']
IMPORT_CHECK = r"(?<![\w.])(?:matgl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MATGL_HELP = [
    "# matgl - مكتبة matgl للغة APL",
]

_MATGL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _matgl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MATGL_CONSTS:
        return MATGL_CONSTS[word]
    if word in MATGL_FUNCS:
        return MATGL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MATGL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MATGL_TOKEN.sub(_matgl_replace, text)
