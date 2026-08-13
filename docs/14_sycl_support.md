<!-- ==== PAGE 734 ==== -->

# SYCL 支持

Intel® oneAPI DPC++/C++ 编译器可编译 C++ 和 SYCL* 源文件，生成同时面向 CPU 和广泛计算加速器的代码。

## SYCL 扩展

Intel® oneAPI DPC++/C++ 编译器支持 SYCL* 语言。除核心 SYCL 功能外，编译器还实现了一些扩展。下表记录了这些扩展的规范。需要注意的几点：

- 实验性：这些扩展中的 API 不稳定。它们可能在编译器的后续版本中被更改甚至移除，恕不另行通知。因此，不建议在生产代码中使用。
- 支持：受支持扩展中的 API 在编译器的未来版本中通常保持稳定，并与应用程序代码保持向后兼容。

| 扩展名称 | 状态（支持/实验性） |
| -------- | ------------------- |
| C and C++ Standard Libraries Support | 支持 |
| sycl_ext_codeplay_enqueue_native_command | 实验性 |
| sycl_ext_codeplay_max_registers_per_work_group_query | 实验性 |
| sycl_ext_intel_buffer_location | 支持 |
| sycl_ext_intel_cache_config | 实验性 |
| sycl_ext_intel_cslice | 支持 |
| sycl_ext_intel_data_flow_pipes_properties | 实验性 |
| sycl_ext_intel_dataflow_pipes | 支持 |
| sycl_ext_intel_device_info | 支持 |
| sycl_ext_intel_esimd | 支持 |
| sycl_ext_intel_esimd_functions | 支持 |
| sycl_ext_intel_fp_control | 实验性 |
| sycl_ext_intel_fpga_device_selector | 支持 |
| sycl_ext_intel_fpga_lsu | 支持 |
| sycl_ext_intel_fpga_reg | 支持 |
| sycl_ext_intel_fpga_task_sequence | 实验性 |
| sycl_ext_intel_grf_size | 实验性 |
| sycl_ext_intel_kernel_args_restrict | 支持 |
| sycl_ext_intel_legacy_image | 支持 |
| sycl_ext_intel_matrix | 实验性 |
| sycl_ext_intel_mem_channel_property | 支持 |

<!-- ==== PAGE 735 ==== -->

| 扩展名称 | 状态（支持/实验性） |
| -------- | ------------------- |
| sycl_ext_intel_queue_immediate_command_list | 支持 |
| sycl_ext_intel_queue_index | 支持 |
| sycl_ext_intel_usm_address_spaces | 支持 |
| sycl_ext_oneapi_accessor_properties | 支持 |
| sycl_ext_oneapi_annotated_arg | 实验性 |
| sycl_ext_oneapi_annotated_ptr | 实验性 |
| sycl_ext_oneapi_assert | 支持 |
| sycl_ext_oneapi_auto_local_range | 实验性 |
| sycl_ext_oneapi_backend_level_zero | 支持 |
| sycl_ext_oneapi_bfloat16 | 支持 |
| sycl_ext_oneapi_bfloat16_math_functions | 实验性 |
| sycl_ext_oneapi_bindless_images | 实验性 |
| sycl_ext_oneapi_complex | 实验性 |
| sycl_ext_oneapi_composite_device | 实验性 |
| sycl_ext_oneapi_copy_optimize | 实验性 |
| sycl_ext_oneapi_cuda_async_barrier | 实验性 |
| sycl_ext_oneapi_cuda_tex_cache_read | 实验性 |
| sycl_ext_oneapi_default_context | 支持 |
| sycl_ext_oneapi_device_architecture | 实验性 |
| sycl_ext_oneapi_device_global | 实验性 |
| sycl_ext_oneapi_discard_queue_events | 支持 |
| sycl_ext_oneapi_dot_accumulate | 支持 |
| sycl_ext_oneapi_enqueue_barrier | 支持 |
| sycl_ext_oneapi_enqueue_functions | 实验性 |
| sycl_ext_oneapi_filter_selector | 支持 |
| sycl_ext_oneapi_free_function_queries | 支持 |
| sycl_ext_oneapi_graph | 实验性 |
| sycl_ext_oneapi_group_load_store | 实验性 |
| sycl_ext_oneapi_group_sort | 实验性 |
| sycl_ext_oneapi_in_order_queue_events | 实验性 |
| sycl_ext_oneapi_invoke_simd | 实验性 |

<!-- ==== PAGE 736 ==== -->

| 扩展名称 | 状态（支持/实验性） |
| -------- | ------------------- |
| sycl_ext_oneapi_kernel_arg_properties | 实验性 |
| sycl_ext_oneapi_kernel_compiler | 实验性 |
| sycl_ext_oneapi_kernel_compiler_opencl | 实验性 |
| sycl_ext_oneapi_kernel_compiler_spirv | 实验性 |
| sycl_ext_oneapi_kernel_properties | 实验性 |
| sycl_ext_oneapi_local_memory | 支持 |
| sycl_ext_oneapi_matrix | 实验性 |
| sycl_ext_oneapi_max_work_group_query | 实验性 |
| sycl_ext_oneapi_memcpy2d | 支持 |
| sycl_ext_oneapi_native_math | 实验性 |
| sycl_ext_oneapi_non_uniform_groups | 实验性 |
| sycl_ext_oneapi_peer_access | 支持 |
| sycl_ext_oneapi_prefetch | 实验性 |
| sycl_ext_oneapi_private_alloca | 实验性 |
| sycl_ext_oneapi_prod | 支持 |
| sycl_ext_oneapi_profiling_tag | 实验性 |
| sycl_ext_oneapi_properties | 实验性 |
| sycl_ext_oneapi_queue_empty | 支持 |
| sycl_ext_oneapi_queue_priority | 支持 |
| sycl_ext_oneapi_raw_kernel_arg | 实验性 |
| sycl_ext_oneapi_root_group | 实验性 |
| sycl_ext_oneapi_srgb | 支持 |
| sycl_ext_oneapi_sub_group_mask | 支持 |
| sycl_ext_oneapi_uniform | 实验性 |
| sycl_ext_oneapi_use_pinned_host_memory_property | 支持 |
| sycl_ext_oneapi_user_defined_reductions | 实验性 |
| sycl_ext_oneapi_usm_device_read_only | 支持 |
| sycl_ext_oneapi_virtual_mem | 实验性 |
| sycl_ext_oneapi_weak_object | 支持 |
| sycl_khr_default_context | 支持 |

<!-- ==== PAGE 737 ==== -->

## 重新分发您的 SYCL* 应用程序

关于重新分发库的基础知识，请参阅 Redistribute Libraries When Deploying Applications。

### 重新分发 SYCL 应用程序时需要包含的文件

- 重新分发时，系统上至少必须提供以下两个文件：
  - libsycl.so.8
  - libur_loader.so.0
- 根据您要支持的平台或后端，必须包含以下文件：
  - 对于 OpenCL™：libur_adapter_opencl.so.0
  - 对于 Intel® oneAPI Level Zero（Level Zero）（未指定后端时的默认后端）：libur_adatper_level_zero.so.0
  - 如果要对 Level Zero 进行运行时级别的调试，则需要 libze_trace_collector.so。
- 此外，根据您的应用程序所使用的可选 SYCL 功能，还必须包含以下文件：
  - 使用 XPTI 时必须包含：
    - libxtpi.a
    - libxptifw.so

### 链接

根据您在 Redistribute Libraries When Deploying Applications 页面中决定采用的应用程序分发方式，请考虑以下事项：

- 静态链接：采用静态链接时，库已经包含在您的应用程序中，无需进一步重新分发。
- 动态链接：采用动态链接时，您可以：
  - 随应用程序一起重新分发：确定所需文件后，将它们包含在安装程序中，以便与您的应用程序同时安装。将所需文件放在与可执行文件相同的位置。
  - 要求用户作为先决条件安装：Intel 提供可重新分发的软件包，其中包含上一节所述的所有可能需要的文件。
    - 在 Linux 上：这些文件可通过常见的系统包管理器获取。
    - 在 Windows 上：这些文件可作为独立下载获取。
- 有关 Linux 和 Windows 的更多信息，请访问 Single Component Downloads and Runtime Versions。

## 从 CUDA* 迁移到 SYCL*

本页内容并非详尽无遗；API 将在后续版本中陆续添加。

以下 API 均已提供基于 sycl::ext::intel::math:: 命名空间的等效实现。

| CUDA API（SDK11.4） | 功能 | 子功能 |
| ------------------- | ---- | ------ |
| cyl_bessel_i0 | 数学函数 | 双精度数学函数 |
| cyl_bessel_i1 | 数学函数 | 双精度数学函数 |
