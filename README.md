# مكتبة xformers للغة APL

مكتبة xformers للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xformers`.

## التثبيت

```
عمار مكتبة تحميل xformers
```

أو من داخل مشروعك:

```apl
استورد xformers
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `xformers`، فلازم تكون متسطبة:

```
pip install xformers
```

## الكلمات اللي بتضيفها

**146 عنصراً عربياً** (الدوال: 129، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسفورميرس_بروفيلير_ابي_بروفيل` | `xformers.profiler.api.profile` | دالة |
| `كسفورميرس_بروفيلير_ابي_ستيب` | `xformers.profiler.api.step` | دالة |
| `كسفورميرس_بروفيلير_بروفيل_اناليزير_اناليزيد_تراك` | `xformers.profiler.profile_analyzer.AnalyzedTrace` | دالة |
| `كسفورميرس_بروفيلير_بروفيل_اناليزير_اناليزيد_تراك_فروم_بروفيل` | `xformers.profiler.profile_analyzer.AnalyzedTrace.from_profile` | دالة |
| `كسفورميرس_بروفيلير_بروفيل_اناليزير_اناليزيد_تراك_كومبوت_مفو` | `xformers.profiler.profile_analyzer.AnalyzedTrace.compute_mfu` | دالة |
| `كسفورميرس_بروفيلير_بروفيل_اناليزير_اناليزيد_تراك_كومبوت_نوم_وبس` | `xformers.profiler.profile_analyzer.AnalyzedTrace.compute_num_ops` | دالة |
| `كسفورميرس_بروفيلير_بروفيل_اناليزير_اناليزيد_تراك_كومبوت_هفو` | `xformers.profiler.profile_analyzer.AnalyzedTrace.compute_hfu` | دالة |
| `كسفورميرس_بروفيلير_بروفيل_اناليزير_فاك_كينيتو_يفينت` | `xformers.profiler.profile_analyzer.FakeKinetoEvent` | دالة |
| `كسفورميرس_بروفيلير_بروفيلير_بي_تورتش_بروفيلير` | `xformers.profiler.profiler.PyTorchProfiler` | دالة |
| `كسفورميرس_بروفيلير_بروفيلير_بي_تورتش_بروفيلير_CUDA_فقط` | `xformers.profiler.profiler.PyTorchProfiler_CUDAOnly` | دالة |
| `كسفورميرس_بروفيلير_بروفيلير_بي_تورتش_بروفيلير_ستيب` | `xformers.profiler.profiler.PyTorchProfiler.step` | دالة |
| `كسفورميرس_بروفيلير_بروفيلير_دكجم_DCGM_بروفيلير` | `xformers.profiler.profiler_dcgm.DCGMProfiler` | دالة |
| `كسفورميرس_بروفيلير_بروفيلير_دكجم_DCGM_بروفيلير_ستيب` | `xformers.profiler.profiler_dcgm.DCGMProfiler.step` | دالة |
| `كسفورميرس_بروفيلير_بروفيلير_ميم_سنابشوتس_بروفيلير` | `xformers.profiler.profiler.MemSnapshotsProfiler` | دالة |
| `كسفورميرس_بروفيلير_بروفيلير_ميم_سنابشوتس_بروفيلير_ستيب` | `xformers.profiler.profiler.MemSnapshotsProfiler.step` | دالة |
| `كسفورميرس_بروفيلير_بروفيلير_نسيغت_بروفيلير` | `xformers.profiler.profiler.NsightProfiler` | دالة |
| `كسفورميرس_بروفيلير_بروفيلير_نسيغت_بروفيلير_ستيب` | `xformers.profiler.profiler.NsightProfiler.step` | دالة |
| `كسفورميرس_بروفيلير_جد_سلويست_اقرأ_واحد_ملف` | `xformers.profiler.find_slowest.read_one_file` | دالة |
| `كسفورميرس_بروفيلير_جد_سلويست_بارس_واحد_ملف` | `xformers.profiler.find_slowest.parse_one_file` | دالة |
| `كسفورميرس_بروفيلير_جد_سلويست_برينت_بروفيلينج_معلومات` | `xformers.profiler.find_slowest.print_profiling_info` | دالة |
| `كسفورميرس_بروفيلير_جد_سلويست_برينت_جسون_اس_داتافرام` | `xformers.profiler.find_slowest.print_json_as_dataframe` | دالة |
| `كسفورميرس_بروفيلير_جد_سلويست_رتّب_نكل_يفينتس` | `xformers.profiler.find_slowest.sort_nccl_events` | دالة |
| `كسفورميرس_بروفيلير_جد_سلويست_كومبوت_ستد_ديف_من_يفينت_دوراتيونس_وفير_رانكس` | `xformers.profiler.find_slowest.compute_std_dev_of_event_durations_over_ranks` | دالة |
| `كسفورميرس_بروفيلير_ديفيك_ليميتس_جلب_ديفيك_ليميتس` | `xformers.profiler.device_limits.get_device_limits` | دالة |
| `كسفورميرس_بروفيلير_ديفيك_ليميتس_ديفيك_حد` | `xformers.profiler.device_limits.DeviceLimit` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_بينتش` | `xformers.benchmarks.benchmark_sequence_parallel_fused.Bench` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_راوند_وب_إلى_نيريست_مولتيبل` | `xformers.benchmarks.benchmark_sequence_parallel_fused.round_up_to_nearest_multiple` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_ستيب` | `xformers.benchmarks.benchmark_sequence_parallel_fused.Step` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_سيناريو` | `xformers.benchmarks.benchmark_sequence_parallel_fused.Scenario` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_شغّل_واحد_رانك` | `xformers.benchmarks.benchmark_sequence_parallel_fused.run_one_rank` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_لاما_07B_FFN` | `xformers.benchmarks.benchmark_sequence_parallel_fused.llama_07B_FFN` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_لاما_07B_MHA` | `xformers.benchmarks.benchmark_sequence_parallel_fused.llama_07B_MHA` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_لاما_70B_FFN` | `xformers.benchmarks.benchmark_sequence_parallel_fused.llama_70B_FFN` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_لاما_70B_MHA` | `xformers.benchmarks.benchmark_sequence_parallel_fused.llama_70B_MHA` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_مين` | `xformers.benchmarks.benchmark_sequence_parallel_fused.main` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_ميرج_اتينتيونس_بينتشمارك_ميرج_اتينتيونس_باكوارد` | `xformers.benchmarks.benchmark_merge_attentions.benchmark_merge_attentions_backward` | دالة |
| `كسفورميرس_بينتشماركس_بينتشمارك_ميرج_اتينتيونس_مين` | `xformers.benchmarks.benchmark_merge_attentions.main` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_إنشاء_ارجبارسير` | `xformers.benchmarks.utils.create_argparser` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_بريتي_باربلوت` | `xformers.benchmarks.utils.pretty_barplot` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_بريتي_برينت` | `xformers.benchmarks.utils.pretty_print` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_بريتي_بلوت` | `xformers.benchmarks.utils.pretty_plot` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_بينتشمارك_شغّل_اند_كومبار` | `xformers.benchmarks.utils.benchmark_run_and_compare` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_بينتشمارك_مين_هيلبير` | `xformers.benchmarks.utils.benchmark_main_helper` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_بينتشمارك_مين_هيلبير_2` | `xformers.benchmarks.utils.benchmark_main_helper2` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_تيست_كاس` | `xformers.benchmarks.utils.TestCase` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_تيمب_فيليس_كتكس` | `xformers.benchmarks.utils.temp_files_ctx` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_جلب_فونك_اسم` | `xformers.benchmarks.utils.get_func_name` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_رمف` | `xformers.benchmarks.utils.rmf` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_ضرب_قاموس` | `xformers.benchmarks.utils.product_dict` | دالة |
| `كسفورميرس_بينتشماركس_وتيلس_نوت_سوبورتيد_ينبوت_خطأ` | `xformers.benchmarks.utils.NotSupportedInputError` | دالة |
| `كسفورميرس_تريتون_يمبورتينج_ليبديفيك_جد` | `xformers.triton.importing.libdevice_find` | دالة |
| `كسفورميرس_سبارس_بلوكسبارس_تينسور_بلوك_سبارس_تينسور` | `xformers.sparse.blocksparse_tensor.BlockSparseTensor` | دالة |
| `كسفورميرس_سبارس_بلوكسبارس_تينسور_بلوك_سبارس_تينسور_قيم` | `xformers.sparse.blocksparse_tensor.BlockSparseTensor.values` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_اسينك_بو` | `xformers.fwbw_overlap.async_bw` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_فاس_باونداري` | `xformers.fwbw_overlap.PhaseBoundary` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_فلوش_بيندينج_بو` | `xformers.fwbw_overlap.flush_pending_bw` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_فلوش_سينجل_بو_مقطع` | `xformers.fwbw_overlap.flush_single_bw_chunk` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_قبل_فوروارد` | `xformers.fwbw_overlap.before_forward` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_وفيرلاب_فو_بو` | `xformers.fwbw_overlap.overlap_fw_bw` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_يفينت_هاندل` | `xformers.fwbw_overlap.EventHandle` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_يفينت_هاندل_كورينت_تدفق_انتظار` | `xformers.fwbw_overlap.EventHandle.current_stream_wait` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_يفينت_وفيرلاب` | `xformers.fwbw_overlap.EventOverlap` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_يفينت_وفيرلاب_كورينت_تدفق_انتظار` | `xformers.fwbw_overlap.EventOverlap.current_stream_wait` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_يفينت_وفيرلاب_هولدير` | `xformers.fwbw_overlap.EventOverlapHolder` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_يفينت_وفيرلاب_هولدير_كابتور` | `xformers.fwbw_overlap.EventOverlapHolder.capture` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_يفينت_وفيرلاب_هولدير_كورينت_تدفق_انتظار` | `xformers.fwbw_overlap.EventOverlapHolder.current_stream_wait` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_ينتير_فاس` | `xformers.fwbw_overlap.enter_phase` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_ينتير_كوم` | `xformers.fwbw_overlap.enter_comm` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_ينتير_كومبوت` | `xformers.fwbw_overlap.enter_compute` | دالة |
| `كسفورميرس_فوبو_وفيرلاب_ينيتيال_بو` | `xformers.fwbw_overlap.InitialBw` | دالة |
| `كسفورميرس_كومبوت_ونك` | `xformers.compute_once` | دالة |
| `كسفورميرس_معلومات_برينت_معلومات` | `xformers.info.print_info` | دالة |
| `كسفورميرس_معلومات_جلب_فيتوريس_ستاتوس` | `xformers.info.get_features_status` | دالة |
| `كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_فوسيد_الجاثير_اند_انيثينج` | `xformers.ops.sequence_parallel_fused_ops.fused_allgather_and_anything` | دالة |
| `كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_فوسيد_الجاثير_اند_لينير` | `xformers.ops.sequence_parallel_fused_ops.fused_allgather_and_linear` | دالة |
| `كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_فوسيد_انيثينج_اند_ريدوسيسكاتير` | `xformers.ops.sequence_parallel_fused_ops.fused_anything_and_reducescatter` | دالة |
| `كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_فوسيد_لينير_اند_ريدوسيسكاتير` | `xformers.ops.sequence_parallel_fused_ops.fused_linear_and_reducescatter` | دالة |
| `كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_انسخ_إلى_موديل_باراليل_ريجيون` | `xformers.ops.differentiable_collectives.copy_to_model_parallel_region` | دالة |
| `كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_جاثير_الونج_أول_ديم` | `xformers.ops.differentiable_collectives.gather_along_first_dim` | دالة |
| `كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_جاثير_الونج_أول_ديم_اسينك` | `xformers.ops.differentiable_collectives.gather_along_first_dim_async` | دالة |
| `كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_جاثير_فروم_تسلسل_باراليل_ريجيون` | `xformers.ops.differentiable_collectives.gather_from_sequence_parallel_region` | دالة |
| `كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_ريدوك_سكاتير_الونج_أول_ديم` | `xformers.ops.differentiable_collectives.reduce_scatter_along_first_dim` | دالة |
| `كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_ريدوك_سكاتير_الونج_أول_ديم_اسينك` | `xformers.ops.differentiable_collectives.reduce_scatter_along_first_dim_async` | دالة |
| `كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_ريدوك_فروم_موديل_باراليل_ريجيون` | `xformers.ops.differentiable_collectives.reduce_from_model_parallel_region` | دالة |
| `كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_سكاتير_إلى_تسلسل_باراليل_ريجيون` | `xformers.ops.differentiable_collectives.scatter_to_sequence_parallel_region` | دالة |
| `كسفورميرس_وبس_ديفيرينتيابل_كوليكتيفيس_كل_ريدوك` | `xformers.ops.differentiable_collectives.all_reduce` | دالة |
| `كسفورميرس_وبس_رمسنورم_RMS_نورم` | `xformers.ops.rmsnorm.RMSNorm` | دالة |
| `كسفورميرس_وبس_رمسنورم_RMS_نورم_فوروارد` | `xformers.ops.rmsnorm.RMSNorm.forward` | دالة |
| `كسفورميرس_وبس_رمسنورم_RMS_نورم_ينكريمينت_اند_فوروارد` | `xformers.ops.rmsnorm.RMSNorm.increment_and_forward_` | دالة |
| `كسفورميرس_وبس_رمسنورم_رمس_نورم` | `xformers.ops.rmsnorm.rms_norm` | دالة |
| `كسفورميرس_وبس_رمسنورم_رمس_نورم_أضف` | `xformers.ops.rmsnorm.rms_norm_add` | دالة |
| `كسفورميرس_وبس_سويجلو_وب_سوي_GLU` | `xformers.ops.swiglu_op.SwiGLU` | دالة |
| `كسفورميرس_وبس_سويجلو_وب_سوي_GLU_فوروارد` | `xformers.ops.swiglu_op.SwiGLU.forward` | دالة |
| `كسفورميرس_وبس_سويجلو_وب_سوي_GLU_وب` | `xformers.ops.swiglu_op.SwiGLUOp` | دالة |
| `كسفورميرس_وبس_سويجلو_وب_سوي_GLU_وب_ديسباتش` | `xformers.ops.swiglu_op.SwiGLUOpDispatch` | دالة |
| `كسفورميرس_وبس_سويجلو_وب_سوي_GLU_وب_ديسباتش_فروم_ارجومينتس` | `xformers.ops.swiglu_op.SwiGLUOpDispatch.from_arguments` | دالة |
| `كسفورميرس_وبس_سويجلو_وب_سوي_GLU_وب_سوبورتس` | `xformers.ops.swiglu_op.SwiGLUOp.supports` | دالة |
| `كسفورميرس_وبس_سويجلو_وب_سويجلو` | `xformers.ops.swiglu_op.swiglu` | دالة |
| `كسفورميرس_وبس_سويجلو_وب_سويجلو_باكيد` | `xformers.ops.swiglu_op.swiglu_packed` | دالة |
| `كسفورميرس_وبس_سيقبار_تسلسل_باراليل_تريلينج_ضرب_مصفوفات` | `xformers.ops.seqpar.sequence_parallel_trailing_matmul` | دالة |
| `كسفورميرس_وبس_سيقبار_تسلسل_باراليل_تريلينج_ضرب_مصفوفات_بود_بريدج` | `xformers.ops.seqpar.sequence_parallel_trailing_matmul_bwd_bridge` | دالة |
| `كسفورميرس_وبس_سيقبار_تسلسل_باراليل_تريلينج_ضرب_مصفوفات_بود_فاك` | `xformers.ops.seqpar.sequence_parallel_trailing_matmul_bwd_fake` | دالة |
| `كسفورميرس_وبس_سيقبار_تسلسل_باراليل_تريلينج_ضرب_مصفوفات_سيتوب_كونتيكست` | `xformers.ops.seqpar.sequence_parallel_trailing_matmul_setup_context` | دالة |
| `كسفورميرس_وبس_سيقبار_تسلسل_باراليل_تريلينج_ضرب_مصفوفات_فود_فاك` | `xformers.ops.seqpar.sequence_parallel_trailing_matmul_fwd_fake` | دالة |
| `كسفورميرس_وبس_سيقبار_تسلسل_باراليل_ليدينج_ضرب_مصفوفات` | `xformers.ops.seqpar.sequence_parallel_leading_matmul` | دالة |
| `كسفورميرس_وبس_سيقبار_تسلسل_باراليل_ليدينج_ضرب_مصفوفات_بود_بريدج` | `xformers.ops.seqpar.sequence_parallel_leading_matmul_bwd_bridge` | دالة |
| `كسفورميرس_وبس_سيقبار_تسلسل_باراليل_ليدينج_ضرب_مصفوفات_بود_فاك` | `xformers.ops.seqpar.sequence_parallel_leading_matmul_bwd_fake` | دالة |
| `كسفورميرس_وبس_سيقبار_تسلسل_باراليل_ليدينج_ضرب_مصفوفات_سيتوب_كونتيكست` | `xformers.ops.seqpar.sequence_parallel_leading_matmul_setup_context` | دالة |
| `كسفورميرس_وبس_سيقبار_تسلسل_باراليل_ليدينج_ضرب_مصفوفات_فود_فاك` | `xformers.ops.seqpar.sequence_parallel_leading_matmul_fwd_fake` | دالة |
| `كسفورميرس_وبس_كومون_أساس_وبيراتور` | `xformers.ops.common.BaseOperator` | دالة |
| `كسفورميرس_وبس_كومون_أساس_وبيراتور_هل_افيلابل` | `xformers.ops.common.BaseOperator.is_available` | دالة |
| `كسفورميرس_وبس_كومون_جلب_كسفورميرس_وبيراتور` | `xformers.ops.common.get_xformers_operator` | دالة |
| `كسفورميرس_وبس_كومون_جلب_وبيراتور` | `xformers.ops.common.get_operator` | دالة |
| `كسفورميرس_وبس_كومون_ريجيستير_وبيراتور` | `xformers.ops.common.register_operator` | دالة |
| `كسفورميرس_وبس_ماسكيد_ضرب_مصفوفات` | `xformers.ops.masked_matmul` | دالة |
| `كسفورميرس_وبس_مودبار_ليرس_رو_باراليل_لينير` | `xformers.ops.modpar_layers.RowParallelLinear` | دالة |
| `كسفورميرس_وبس_مودبار_ليرس_رو_باراليل_لينير_فوروارد` | `xformers.ops.modpar_layers.RowParallelLinear.forward` | دالة |
| `كسفورميرس_وبس_مودبار_ليرس_كولومن_باراليل_لينير` | `xformers.ops.modpar_layers.ColumnParallelLinear` | دالة |
| `كسفورميرس_وبس_مودبار_ليرس_كولومن_باراليل_لينير_فوروارد` | `xformers.ops.modpar_layers.ColumnParallelLinear.forward` | دالة |
| `كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف` | `xformers.ops.indexing.scaled_index_add` | دالة |
| `كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_بو` | `xformers.ops.indexing.ScaledIndexAddBw` | دالة |
| `كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_فو` | `xformers.ops.indexing.ScaledIndexAddFw` | دالة |
| `كسفورميرس_وبس_ينديكسينج_فهرس_سيليكت` | `xformers.ops.indexing.IndexSelect` | دالة |
| `كسفورميرس_وبس_ينديكسينج_فهرس_سيليكت_كات` | `xformers.ops.indexing.index_select_cat` | دالة |
| `كسفورميرس_وتيلس_جلب_ريجيستري_مزخرف` | `xformers.utils.get_registry_decorator` | دالة |
| `كسفورميرس_وتيلس_جينيرات_ماتشينج_إعداد` | `xformers.utils.generate_matching_config` | دالة |
| `كسفورميرس_وتيلس_دو_بينتش_كوداجراف` | `xformers.utils.do_bench_cudagraph` | دالة |
| `كسفورميرس_وتيلس_عنصر` | `xformers.utils.Item` | دالة |
| `كسفورميرس_وتيلس_يمبورت_كل_مودوليس` | `xformers.utils.import_all_modules` | دالة |
| `كسفورميرس_بروفيلير_بروفيلير_دكجم_DCGM_بروفيلير_افيلابل` | `xformers.profiler.profiler_dcgm.DCGM_PROFILER_AVAILABLE` | ثابت |
| `كسفورميرس_بروفيلير_بروفيلير_دكجم_DCGM_بيثون_PATH` | `xformers.profiler.profiler_dcgm.DCGM_PYTHON_PATH` | ثابت |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_LLAMA_07B_D` | `xformers.benchmarks.benchmark_sequence_parallel_fused.LLAMA_07B_D` | ثابت |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_LLAMA_07B_SLEN` | `xformers.benchmarks.benchmark_sequence_parallel_fused.LLAMA_07B_SLEN` | ثابت |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_LLAMA_70B_D` | `xformers.benchmarks.benchmark_sequence_parallel_fused.LLAMA_70B_D` | ثابت |
| `كسفورميرس_بينتشماركس_بينتشمارك_تسلسل_باراليل_فوسيد_LLAMA_70B_SLEN` | `xformers.benchmarks.benchmark_sequence_parallel_fused.LLAMA_70B_SLEN` | ثابت |
| `كسفورميرس_بينتشماركس_وتيلس_META_الجوريثم` | `xformers.benchmarks.utils.META_ALGORITHM` | ثابت |
| `كسفورميرس_معلومات_DCGM_بروفيلير_افيلابل` | `xformers.info.DCGM_PROFILER_AVAILABLE` | ثابت |
| `كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_COMMS_READY_تشانيل` | `xformers.ops.sequence_parallel_fused_ops.COMMS_READY_CHANNEL` | ثابت |
| `كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_MS_IN_S` | `xformers.ops.sequence_parallel_fused_ops.MS_IN_S` | ثابت |
| `كسفورميرس_وبس_تسلسل_باراليل_فوسيد_وبس_OP_فينيشيد_تشانيل` | `xformers.ops.sequence_parallel_fused_ops.OP_FINISHED_CHANNEL` | ثابت |
| `كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_بو_NAME` | `xformers.ops.indexing.ScaledIndexAddBw.NAME` | ثابت |
| `كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_بو_وبيراتور_كاتيجوري` | `xformers.ops.indexing.ScaledIndexAddBw.OPERATOR_CATEGORY` | ثابت |
| `كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_فو_NAME` | `xformers.ops.indexing.ScaledIndexAddFw.NAME` | ثابت |
| `كسفورميرس_وبس_ينديكسينج_سكاليد_فهرس_أضف_فو_وبيراتور_كاتيجوري` | `xformers.ops.indexing.ScaledIndexAddFw.OPERATOR_CATEGORY` | ثابت |
| `كسفورميرس_وبس_ينديكسينج_فهرس_سيليكت_NAME` | `xformers.ops.indexing.IndexSelect.NAME` | ثابت |
| `كسفورميرس_وبس_ينديكسينج_فهرس_سيليكت_وبيراتور_كاتيجوري` | `xformers.ops.indexing.IndexSelect.OPERATOR_CATEGORY` | ثابت |
