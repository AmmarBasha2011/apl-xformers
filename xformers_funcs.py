"""مولّد تلقائياً — مكتبة xformers لـ APL.

مكتبة xformers للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xformers، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XFORMERS_FUNCS = {
    "كسفورميرس_بروفيلير_ابي_بروفيل": "xformers.profiler.api.profile",
    "كسفورميرس_بروفيلير_ابي_ستيب": "xformers.profiler.api.step",
    "كسفورميرس_بروفيلير_بروفيل_اناليزير_اناليزيد_تراك": "xformers.profiler.profile_analyzer.AnalyzedTrace",
    "كسفورميرس_بروفيلير_بروفيل_اناليزير_اناليزيد_تراك_فروم_بروفيل": "xformers.profiler.profile_analyzer.AnalyzedTrace.from_profile",
    "كسفورميرس_بروفيلير_بروفيل_اناليزير_اناليزيد_تراك_كومبوت_مفو": "xformers.profiler.profile_analyzer.AnalyzedTrace.compute_mfu",
    "كسفورميرس_بروفيلير_بروفيل_اناليزير_اناليزيد_تراك_كومبوت_نوم_وبس": "xformers.profiler.profile_analyzer.AnalyzedTrace.compute_num_ops",
    "كسفورميرس_بروفيلير_بروفيل_اناليزير_اناليزيد_تراك_كومبوت_هفو": "xformers.profiler.profile_analyzer.AnalyzedTrace.compute_hfu",
    "كسفورميرس_بروفيلير_بروفيل_اناليزير_فاك_كينيتو_يفينت": "xformers.profiler.profile_analyzer.FakeKinetoEvent",
    "كسفورميرس_بروفيلير_بروفيلير_بي_تورتش_بروفيلير": "xformers.profiler.profiler.PyTorchProfiler",
    "كسفورميرس_بروفيلير_بروفيلير_بي_تورتش_بروفيلير_CUDA_فقط": "xformers.profiler.profiler.PyTorchProfiler_CUDAOnly",
    "كسفورميرس_بروفيلير_بروفيلير_بي_تورتش_بروفيلير_ستيب": "xformers.profiler.profiler.PyTorchProfiler.step",
    "كسفورميرس_بروفيلير_بروفيلير_دكجم_DCGM_بروفيلير": "xformers.profiler.profiler_dcgm.DCGMProfiler",
    "كسفورميرس_بروفيلير_بروفيلير_دكجم_DCGM_بروفيلير_ستيب": "xformers.profiler.profiler_dcgm.DCGMProfiler.step",
    "كسفورميرس_بروفيلير_بروفيلير_ميم_سنابشوتس_بروفيلير": "xformers.profiler.profiler.MemSnapshotsProfiler",
    "كسفورميرس_بروفيلير_بروفيلير_ميم_سنابشوتس_بروفيلير_ستيب": "xformers.profiler.profiler.MemSnapshotsProfiler.step",
    "كسفورميرس_بروفيلير_بروفيلير_نسيغت_بروفيلير": "xformers.profiler.profiler.NsightProfiler",
    "كسفورميرس_بروفيلير_بروفيلير_نسيغت_بروفيلير_ستيب": "xformers.profiler.profiler.NsightProfiler.step",
    "كسفورميرس_بروفيلير_جد_سلويست_اقرأ_واحد_ملف": "xformers.profiler.find_slowest.read_one_file",
    "كسفورميرس_بروفيلير_جد_سلويست_بارس_واحد_ملف": "xformers.profiler.find_slowest.parse_one_file",
    "كسفورميرس_بروفيلير_جد_سلويست_برينت_بروفيلينج_معلومات": "xformers.profiler.find_slowest.print_profiling_info",
    "كسفورميرس_بروفيلير_جد_سلويست_برينت_جسون_اس_داتافرام": "xformers.profiler.find_slowest.print_json_as_dataframe",
    "كسفورميرس_بروفيلير_جد_سلويست_رتّب_نكل_يفينتس": "xformers.profiler.find_slowest.sort_nccl_events",
    "كسفورميرس_بروفيلير_جد_سلويست_كومبوت_ستد_ديف_من_يفينت_دوراتيونس_وفير_رانكس": "xformers.profiler.find_slowest.compute_std_dev_of_event_durations_over_ranks",
    "كسفورميرس_بروفيلير_ديفيك_ليميتس_جلب_ديفيك_ليميتس": "xformers.profiler.device_limits.get_device_limits",
    "كسفورميرس_بروفيلير_ديفيك_ليميتس_ديفيك_حد": "xformers.profiler.device_limits.DeviceLimit",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_بينتش": "xformers.benchmarks.benchmark_sequence_parallel_fused.Bench",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_راوند_وب_إلى_نيريست_مولتيبل": "xformers.benchmarks.benchmark_sequence_parallel_fused.round_up_to_nearest_multiple",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_ستيب": "xformers.benchmarks.benchmark_sequence_parallel_fused.Step",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_سيناريو": "xformers.benchmarks.benchmark_sequence_parallel_fused.Scenario",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_شغّل_واحد_رانك": "xformers.benchmarks.benchmark_sequence_parallel_fused.run_one_rank",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_لاما_07B_FFN": "xformers.benchmarks.benchmark_sequence_parallel_fused.llama_07B_FFN",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_لاما_07B_MHA": "xformers.benchmarks.benchmark_sequence_parallel_fused.llama_07B_MHA",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_لاما_70B_FFN": "xformers.benchmarks.benchmark_sequence_parallel_fused.llama_70B_FFN",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_لاما_70B_MHA": "xformers.benchmarks.benchmark_sequence_parallel_fused.llama_70B_MHA",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_مين": "xformers.benchmarks.benchmark_sequence_parallel_fused.main",
    "كسفورميرس_بينتشماركس_بينتشمارك_ميرج_اتينتيونس_بينتشمارك_ميرج_اتينتيونس_باكوارد": "xformers.benchmarks.benchmark_merge_attentions.benchmark_merge_attentions_backward",
    "كسفورميرس_بينتشماركس_بينتشمارك_ميرج_اتينتيونس_مين": "xformers.benchmarks.benchmark_merge_attentions.main",
    "كسفورميرس_بينتشماركس_وتيلس_إنشاء_ارجبارسير": "xformers.benchmarks.utils.create_argparser",
    "كسفورميرس_بينتشماركس_وتيلس_بريتي_باربلوت": "xformers.benchmarks.utils.pretty_barplot",
    "كسفورميرس_بينتشماركس_وتيلس_بريتي_برينت": "xformers.benchmarks.utils.pretty_print",
    "كسفورميرس_بينتشماركس_وتيلس_بريتي_بلوت": "xformers.benchmarks.utils.pretty_plot",
    "كسفورميرس_بينتشماركس_وتيلس_بينتشمارك_شغّل_اند_كومبار": "xformers.benchmarks.utils.benchmark_run_and_compare",
    "كسفورميرس_بينتشماركس_وتيلس_بينتشمارك_مين_هيلبير": "xformers.benchmarks.utils.benchmark_main_helper",
    "كسفورميرس_بينتشماركس_وتيلس_بينتشمارك_مين_هيلبير_2": "xformers.benchmarks.utils.benchmark_main_helper2",
    "كسفورميرس_بينتشماركس_وتيلس_تيست_كاس": "xformers.benchmarks.utils.TestCase",
    "كسفورميرس_بينتشماركس_وتيلس_تيمب_فيليس_كتكس": "xformers.benchmarks.utils.temp_files_ctx",
    "كسفورميرس_بينتشماركس_وتيلس_جلب_فونك_اسم": "xformers.benchmarks.utils.get_func_name",
    "كسفورميرس_بينتشماركس_وتيلس_رمف": "xformers.benchmarks.utils.rmf",
    "كسفورميرس_بينتشماركس_وتيلس_ضرب_قاموس": "xformers.benchmarks.utils.product_dict",
    "كسفورميرس_بينتشماركس_وتيلس_نوت_سوبورتيد_ينبوت_خطأ": "xformers.benchmarks.utils.NotSupportedInputError",
    "كسفورميرس_تريتون_يمبورتينج_ليبديفيك_جد": "xformers.triton.importing.libdevice_find",
    "كسفورميرس_سبارس_بلوكسبارس_تينسور_بلوك_سبارس_تينسور": "xformers.sparse.blocksparse_tensor.BlockSparseTensor",
    "كسفورميرس_سبارس_بلوكسبارس_تينسور_بلوك_سبارس_تينسور_قيم": "xformers.sparse.blocksparse_tensor.BlockSparseTensor.values",
    "كسفورميرس_فوبو_وفيرلاب_اسينك_بو": "xformers.fwbw_overlap.async_bw",
    "كسفورميرس_فوبو_وفيرلاب_فاس_باونداري": "xformers.fwbw_overlap.PhaseBoundary",
    "كسفورميرس_فوبو_وفيرلاب_فلوش_بيندينج_بو": "xformers.fwbw_overlap.flush_pending_bw",
    "كسفورميرس_فوبو_وفيرلاب_فلوش_سينجل_بو_مقطع": "xformers.fwbw_overlap.flush_single_bw_chunk",
    "كسفورميرس_فوبو_وفيرلاب_قبل_فوروارد": "xformers.fwbw_overlap.before_forward",
    "كسفورميرس_فوبو_وفيرلاب_وفيرلاب_فو_بو": "xformers.fwbw_overlap.overlap_fw_bw",
    "كسفورميرس_فوبو_وفيرلاب_يفينت_هاندل": "xformers.fwbw_overlap.EventHandle",
    "كسفورميرس_فوبو_وفيرلاب_يفينت_هاندل_كورينت_تدفق_انتظار": "xformers.fwbw_overlap.EventHandle.current_stream_wait",
    "كسفورميرس_فوبو_وفيرلاب_يفينت_وفيرلاب": "xformers.fwbw_overlap.EventOverlap",
    "كسفورميرس_فوبو_وفيرلاب_يفينت_وفيرلاب_كورينت_تدفق_انتظار": "xformers.fwbw_overlap.EventOverlap.current_stream_wait",
    "كسفورميرس_فوبو_وفيرلاب_يفينت_وفيرلاب_هولدير": "xformers.fwbw_overlap.EventOverlapHolder",
    "كسفورميرس_فوبو_وفيرلاب_يفينت_وفيرلاب_هولدير_كابتور": "xformers.fwbw_overlap.EventOverlapHolder.capture",
    "كسفورميرس_فوبو_وفيرلاب_يفينت_وفيرلاب_هولدير_كورينت_تدفق_انتظار": "xformers.fwbw_overlap.EventOverlapHolder.current_stream_wait",
    "كسفورميرس_فوبو_وفيرلاب_ينتير_فاس": "xformers.fwbw_overlap.enter_phase",
    "كسفورميرس_فوبو_وفيرلاب_ينتير_كوم": "xformers.fwbw_overlap.enter_comm",
    "كسفورميرس_فوبو_وفيرلاب_ينتير_كومبوت": "xformers.fwbw_overlap.enter_compute",
    "كسفورميرس_فوبو_وفيرلاب_ينيتيال_بو": "xformers.fwbw_overlap.InitialBw",
    "كسفورميرس_كومبوت_ونك": "xformers.compute_once",
    "كسفورميرس_معلومات_برينت_معلومات": "xformers.info.print_info",
    "كسفورميرس_معلومات_جلب_فيتوريس_ستاتوس": "xformers.info.get_features_status",
    "كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_فوسيد_الجاثير_اند_انيثينج": "xformers.ops.sequence_parallel_fused_ops.fused_allgather_and_anything",
    "كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_فوسيد_الجاثير_اند_لينير": "xformers.ops.sequence_parallel_fused_ops.fused_allgather_and_linear",
    "كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_فوسيد_انيثينج_اند_ريدوسيسكاتير": "xformers.ops.sequence_parallel_fused_ops.fused_anything_and_reducescatter",
    "كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_فوسيد_لينير_اند_ريدوسيسكاتير": "xformers.ops.sequence_parallel_fused_ops.fused_linear_and_reducescatter",
    "كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_انسخ_إلى_موديل_باراليل_ريجيون": "xformers.ops.differentiable_collectives.copy_to_model_parallel_region",
    "كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_جاثير_الونج_أول_ديم": "xformers.ops.differentiable_collectives.gather_along_first_dim",
    "كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_جاثير_الونج_أول_ديم_اسينك": "xformers.ops.differentiable_collectives.gather_along_first_dim_async",
    "كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_جاثير_فروم_تسلسل_باراليل_ريجيون": "xformers.ops.differentiable_collectives.gather_from_sequence_parallel_region",
    "كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_ريدوك_سكاتير_الونج_أول_ديم": "xformers.ops.differentiable_collectives.reduce_scatter_along_first_dim",
    "كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_ريدوك_سكاتير_الونج_أول_ديم_اسينك": "xformers.ops.differentiable_collectives.reduce_scatter_along_first_dim_async",
    "كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_ريدوك_فروم_موديل_باراليل_ريجيون": "xformers.ops.differentiable_collectives.reduce_from_model_parallel_region",
    "كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_سكاتير_إلى_تسلسل_باراليل_ريجيون": "xformers.ops.differentiable_collectives.scatter_to_sequence_parallel_region",
    "كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_كل_ريدوك": "xformers.ops.differentiable_collectives.all_reduce",
    "كسفورميرس_وبس_رمسنورم_RMS_نورم": "xformers.ops.rmsnorm.RMSNorm",
    "كسفورميرس_وبس_رمسنورم_RMS_نورم_فوروارد": "xformers.ops.rmsnorm.RMSNorm.forward",
    "كسفورميرس_وبس_رمسنورم_RMS_نورم_ينكريمينت_اند_فوروارد": "xformers.ops.rmsnorm.RMSNorm.increment_and_forward_",
    "كسفورميرس_وبس_رمسنورم_رمس_نورم": "xformers.ops.rmsnorm.rms_norm",
    "كسفورميرس_وبس_رمسنورم_رمس_نورم_أضف": "xformers.ops.rmsnorm.rms_norm_add",
    "كسفورميرس_وبس_سويجلو_وب_سوي_GLU": "xformers.ops.swiglu_op.SwiGLU",
    "كسفورميرس_وبس_سويجلو_وب_سوي_GLU_فوروارد": "xformers.ops.swiglu_op.SwiGLU.forward",
    "كسفورميرس_وبس_سويجلو_وب_سوي_GLU_وب": "xformers.ops.swiglu_op.SwiGLUOp",
    "كسفورميرس_وبس_سويجلو_وب_سوي_GLU_وب_ديسباتش": "xformers.ops.swiglu_op.SwiGLUOpDispatch",
    "كسفورميرس_وبس_سويجلو_وب_سوي_GLU_وب_ديسباتش_فروم_ارجومينتس": "xformers.ops.swiglu_op.SwiGLUOpDispatch.from_arguments",
    "كسفورميرس_وبس_سويجلو_وب_سوي_GLU_وب_سوبورتس": "xformers.ops.swiglu_op.SwiGLUOp.supports",
    "كسفورميرس_وبس_سويجلو_وب_سويجلو": "xformers.ops.swiglu_op.swiglu",
    "كسفورميرس_وبس_سويجلو_وب_سويجلو_باكيد": "xformers.ops.swiglu_op.swiglu_packed",
    "كسفورميرس_وبس_سيقبار_تسلسل_باراليل_تريلينج_ضرب_مصفوفات": "xformers.ops.seqpar.sequence_parallel_trailing_matmul",
    "كسفورميرس_وبس_سيقبار_تسلسل_باراليل_تريلينج_ضرب_مصفوفات_بود_بريدج": "xformers.ops.seqpar.sequence_parallel_trailing_matmul_bwd_bridge",
    "كسفورميرس_وبس_سيقبار_تسلسل_باراليل_تريلينج_ضرب_مصفوفات_بود_فاك": "xformers.ops.seqpar.sequence_parallel_trailing_matmul_bwd_fake",
    "كسفورميرس_وبس_سيقبار_تسلسل_باراليل_تريلينج_ضرب_مصفوفات_سيتوب_كونتيكست": "xformers.ops.seqpar.sequence_parallel_trailing_matmul_setup_context",
    "كسفورميرس_وبس_سيقبار_تسلسل_باراليل_تريلينج_ضرب_مصفوفات_فود_فاك": "xformers.ops.seqpar.sequence_parallel_trailing_matmul_fwd_fake",
    "كسفورميرس_وبس_سيقبار_تسلسل_باراليل_ليدينج_ضرب_مصفوفات": "xformers.ops.seqpar.sequence_parallel_leading_matmul",
    "كسفورميرس_وبس_سيقبار_تسلسل_باراليل_ليدينج_ضرب_مصفوفات_بود_بريدج": "xformers.ops.seqpar.sequence_parallel_leading_matmul_bwd_bridge",
    "كسفورميرس_وبس_سيقبار_تسلسل_باراليل_ليدينج_ضرب_مصفوفات_بود_فاك": "xformers.ops.seqpar.sequence_parallel_leading_matmul_bwd_fake",
    "كسفورميرس_وبس_سيقبار_تسلسل_باراليل_ليدينج_ضرب_مصفوفات_سيتوب_كونتيكست": "xformers.ops.seqpar.sequence_parallel_leading_matmul_setup_context",
    "كسفورميرس_وبس_سيقبار_تسلسل_باراليل_ليدينج_ضرب_مصفوفات_فود_فاك": "xformers.ops.seqpar.sequence_parallel_leading_matmul_fwd_fake",
    "كسفورميرس_وبس_كومون_أساس_وبيراتور": "xformers.ops.common.BaseOperator",
    "كسفورميرس_وبس_كومون_أساس_وبيراتور_هل_افيلابل": "xformers.ops.common.BaseOperator.is_available",
    "كسفورميرس_وبس_كومون_جلب_كسفورميرس_وبيراتور": "xformers.ops.common.get_xformers_operator",
    "كسفورميرس_وبس_كومون_جلب_وبيراتور": "xformers.ops.common.get_operator",
    "كسفورميرس_وبس_كومون_ريجيستير_وبيراتور": "xformers.ops.common.register_operator",
    "كسفورميرس_وبس_ماسكيد_ضرب_مصفوفات": "xformers.ops.masked_matmul",
    "كسفورميرس_وبس_مودبار_ليرس_رو_باراليل_لينير": "xformers.ops.modpar_layers.RowParallelLinear",
    "كسفورميرس_وبس_مودبار_ليرس_رو_باراليل_لينير_فوروارد": "xformers.ops.modpar_layers.RowParallelLinear.forward",
    "كسفورميرس_وبس_مودبار_ليرس_كولومن_باراليل_لينير": "xformers.ops.modpar_layers.ColumnParallelLinear",
    "كسفورميرس_وبس_مودبار_ليرس_كولومن_باراليل_لينير_فوروارد": "xformers.ops.modpar_layers.ColumnParallelLinear.forward",
    "كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف": "xformers.ops.indexing.scaled_index_add",
    "كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_بو": "xformers.ops.indexing.ScaledIndexAddBw",
    "كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_فو": "xformers.ops.indexing.ScaledIndexAddFw",
    "كسفورميرس_وبس_ينديكسينج_فهرس_سيليكت": "xformers.ops.indexing.IndexSelect",
    "كسفورميرس_وبس_ينديكسينج_فهرس_سيليكت_كات": "xformers.ops.indexing.index_select_cat",
    "كسفورميرس_وتيلس_جلب_ريجيستري_مزخرف": "xformers.utils.get_registry_decorator",
    "كسفورميرس_وتيلس_جينيرات_ماتشينج_إعداد": "xformers.utils.generate_matching_config",
    "كسفورميرس_وتيلس_دو_بينتش_كوداجراف": "xformers.utils.do_bench_cudagraph",
    "كسفورميرس_وتيلس_عنصر": "xformers.utils.Item",
    "كسفورميرس_وتيلس_يمبورت_كل_مودوليس": "xformers.utils.import_all_modules",
}

XFORMERS_CONSTS = {
    "كسفورميرس_بروفيلير_بروفيلير_دكجم_DCGM_بروفيلير_افيلابل": "xformers.profiler.profiler_dcgm.DCGM_PROFILER_AVAILABLE",
    "كسفورميرس_بروفيلير_بروفيلير_دكجم_DCGM_بيثون_PATH": "xformers.profiler.profiler_dcgm.DCGM_PYTHON_PATH",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_LLAMA_07B_D": "xformers.benchmarks.benchmark_sequence_parallel_fused.LLAMA_07B_D",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_LLAMA_07B_SLEN": "xformers.benchmarks.benchmark_sequence_parallel_fused.LLAMA_07B_SLEN",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_LLAMA_70B_D": "xformers.benchmarks.benchmark_sequence_parallel_fused.LLAMA_70B_D",
    "كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_LLAMA_70B_SLEN": "xformers.benchmarks.benchmark_sequence_parallel_fused.LLAMA_70B_SLEN",
    "كسفورميرس_بينتشماركس_وتيلس_META_الجوريثم": "xformers.benchmarks.utils.META_ALGORITHM",
    "كسفورميرس_معلومات_DCGM_بروفيلير_افيلابل": "xformers.info.DCGM_PROFILER_AVAILABLE",
    "كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_COMMS_READY_تشانيل": "xformers.ops.sequence_parallel_fused_ops.COMMS_READY_CHANNEL",
    "كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_MS_IN_S": "xformers.ops.sequence_parallel_fused_ops.MS_IN_S",
    "كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_OP_فينيشيد_تشانيل": "xformers.ops.sequence_parallel_fused_ops.OP_FINISHED_CHANNEL",
    "كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_بو_NAME": "xformers.ops.indexing.ScaledIndexAddBw.NAME",
    "كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_بو_وبيراتور_كاتيجوري": "xformers.ops.indexing.ScaledIndexAddBw.OPERATOR_CATEGORY",
    "كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_فو_NAME": "xformers.ops.indexing.ScaledIndexAddFw.NAME",
    "كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_فو_وبيراتور_كاتيجوري": "xformers.ops.indexing.ScaledIndexAddFw.OPERATOR_CATEGORY",
    "كسفورميرس_وبس_ينديكسينج_فهرس_سيليكت_NAME": "xformers.ops.indexing.IndexSelect.NAME",
    "كسفورميرس_وبس_ينديكسينج_فهرس_سيليكت_وبيراتور_كاتيجوري": "xformers.ops.indexing.IndexSelect.OPERATOR_CATEGORY",
}

IMPORT_MODULES = ['xformers', 'xformers.benchmarks.benchmark_merge_attentions', 'xformers.benchmarks.benchmark_sequence_parallel_fused', 'xformers.benchmarks.utils', 'xformers.checkpoint', 'xformers.fwbw_overlap', 'xformers.info', 'xformers.ops', 'xformers.ops.common', 'xformers.ops.differentiable_collectives', 'xformers.ops.indexing', 'xformers.ops.modpar_layers', 'xformers.ops.rmsnorm', 'xformers.ops.seqpar', 'xformers.ops.sequence_parallel_fused_ops', 'xformers.ops.swiglu_op', 'xformers.ops.tiled_matmul', 'xformers.ops.unbind', 'xformers.profiler.api', 'xformers.profiler.device_limits', 'xformers.profiler.find_slowest', 'xformers.profiler.profile_analyzer', 'xformers.profiler.profiler', 'xformers.profiler.profiler_dcgm', 'xformers.sparse.blocksparse_tensor', 'xformers.triton.importing', 'xformers.utils']
IMPORT_CHECK = r"(?<![\w.])(?:xformers)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XFORMERS_HELP = [
    "# xformers - مكتبة xformers للغة APL",
]

_XFORMERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xformers_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XFORMERS_CONSTS:
        return XFORMERS_CONSTS[word]
    if word in XFORMERS_FUNCS:
        return XFORMERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XFORMERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XFORMERS_TOKEN.sub(_xformers_replace, text)
