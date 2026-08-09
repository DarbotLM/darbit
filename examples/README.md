<a href="https://github.com/darbotlm/darbit/" target="_blank"><img src="https://raw.githubusercontent.com/darbotlm/darbit/main/logo/darbit_Logotype_Original.svg" width="320" alt="darbit logo"></a>

# darbit YOLO Examples

> [!WARNING]
> The examples in this directory are community-contributed and showcase creative ways to use darbit YOLO models. While we truly appreciate these contributions, they may not always reflect the latest best practices or receive regular updates. To help streamline our codebase and focus our resources on maintaining comprehensive, up-to-date official documentation and guides, we plan to retire these examples in a future darbit release.

Welcome to the darbit examples directory! This collection showcases practical applications and detailed walkthroughs for integrating [darbit YOLO models](https://darbotlm.github.io/darbit/models) into various real-world projects. Explore Python scripts and Jupyter notebooks designed to help you leverage the power of models like [darbit YOLO26](https://darbotlm.github.io/darbit/models/yolo26) for tasks like [object detection](https://darbotlm.github.io/darbit/tasks/detect), [instance segmentation](https://darbotlm.github.io/darbit/tasks/segment), [semantic segmentation](https://darbotlm.github.io/darbit/tasks/semantic), [pose estimation](https://darbotlm.github.io/darbit/tasks/pose), and more.

Whether you're deploying models on [edge devices](https://github.com/darbotlm/darbit/glossary/edge-ai) using formats like [ONNX](https://darbotlm.github.io/darbit/integrations/onnx) with [ONNX Runtime](https://onnxruntime.ai/), optimizing with [TensorRT](https://darbotlm.github.io/darbit/integrations/tensorrt) on NVIDIA Jetson, using [OpenVINO](https://darbotlm.github.io/darbit/integrations/openvino) for Intel hardware, or integrating with frameworks like [OpenCV](https://opencv.org/), these examples provide valuable insights and code snippets. Find inspiration for your next [computer vision](https://github.com/darbotlm/darbit/glossary/computer-vision-cv) project and see how others are using darbit YOLO to build innovative [AI solutions](https://github.com/darbotlm/darbit/solutions) on platforms ranging from C++ and C# to Python and Rust.

## Example Applications

Browse through the community-contributed examples below. These projects demonstrate various use cases and deployment strategies for darbit YOLO models across different platforms and programming languages. All C++ examples are grouped together under [`./cpp`](./cpp) with a combined build-and-test guide.

### C++

All C++ examples live under [`./cpp`](./cpp) and support every YOLO task and generation. See the [C++ examples guide](./cpp) for a combined build-and-test walkthrough.

| Title                                      | Backend      | Contributor                                                                                                                                                                                       |
| ------------------------------------------ | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [YOLO OpenCV DNN CPP](./cpp/OpenCV-DNN)    | OpenCV DNN   | [Justas Bartnykas](https://github.com/JustasBart)                                                                                                                                                 |
| [YOLO ONNX Runtime CPP](./cpp/ONNXRuntime) | ONNX Runtime | [DennisJcy](https://github.com/DennisJcy), [Onuralp Sezer](https://github.com/onuralpszr)                                                                                                         |
| [YOLO LibTorch CPP](./cpp/LibTorch)        | LibTorch     | [Myyura](https://github.com/Myyura)                                                                                                                                                               |
| [YOLO OpenVINO CPP](./cpp/OpenVINO)        | OpenVINO     | [Erlangga Yudi Pradana](https://github.com/rlggyp)                                                                                                                                                |
| [YOLO MNN CPP](./cpp/MNN)                  | MNN          | [Khoi VN](https://github.com/vnk8071)                                                                                                                                                             |
| [YOLO Triton CPP](./cpp/Triton)            | Triton       | [Ahmet Selim Demirel](https://github.com/asdemirel), [Doğan Mehmet Başoğlu](https://github.com/doganmb), [Enes Uzun](https://github.com/uzunenes), [Mevlüt Ardıç](https://github.com/mevlutardic) |

### Python

| Title                                                                                                                                     | Backend               | Contributor                                                                                                                                         |
| ----------------------------------------------------------------------------------------------------------------------------------------- | --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| [YOLO OpenCV ONNX Detection](./YOLOv8-OpenCV-ONNX-Python)                                                                                 | OpenCV / ONNX         | [Farid Inawan](https://github.com/frdteknikelektro)                                                                                                 |
| [YOLOv8 ONNX Runtime](./YOLOv8-ONNXRuntime)                                                                                               | ONNX Runtime          | [Semih Demirel](https://github.com/semihhdemirel)                                                                                                   |
| [RTDETR ONNX Runtime](./RTDETR-ONNXRuntime-Python)                                                                                        | ONNX Runtime          | [Semih Demirel](https://github.com/semihhdemirel)                                                                                                   |
| [YOLOv8 Segmentation ONNX Runtime](./YOLOv8-Segmentation-ONNXRuntime-Python)                                                              | ONNX Runtime          | [jamjamjon](https://github.com/jamjamjon)                                                                                                           |
| [YOLOv8 SAHI Video Inference](https://github.com/RizwanMunawar/darbit/blob/main/examples/YOLOv8-SAHI-Inference-Video/yolov8_sahi.py) | SAHI                  | [Muhammad Rizwan Munawar](https://github.com/RizwanMunawar) ([See also SAHI Guide](https://darbotlm.github.io/darbit/guides/sahi-tiled-inference))       |
| [YOLOv8 Region Counter](https://github.com/RizwanMunawar/darbit/blob/main/examples/YOLOv8-Region-Counter/yolov8_region_counter.py)   | Region Counting       | [Muhammad Rizwan Munawar](https://github.com/RizwanMunawar) ([See also Region Counting Guide](https://darbotlm.github.io/darbit/guides/region-counting)) |
| [YOLOv8 on NVIDIA Jetson (TensorRT and DeepStream)](https://wiki.seeedstudio.com/YOLOv8-DeepStream-TRT-Jetson/)                           | TensorRT / DeepStream | [Lakshantha](https://github.com/lakshanthad) ([See also DeepStream Guide](https://darbotlm.github.io/darbit/guides/deepstream-nvidia-jetson))            |

### Rust

| Title                                                             | Backend      | Contributor                               |
| ----------------------------------------------------------------- | ------------ | ----------------------------------------- |
| [YOLOv8 All Tasks ONNX Runtime Rust](./YOLOv8-ONNXRuntime-Rust)   | ONNX Runtime | [jamjamjon](https://github.com/jamjamjon) |
| [YOLOv5-YOLO11 ONNX Runtime Rust](./YOLO-Series-ONNXRuntime-Rust) | ONNX Runtime | [jamjamjon](https://github.com/jamjamjon) |

### C# / .NET

| Title                                                                              | Backend      | Contributor                                     |
| ---------------------------------------------------------------------------------- | ------------ | ----------------------------------------------- |
| [YOLO C# ONNX Runtime (YoloSharp)](https://github.com/dme-compunet/YoloSharp)      | ONNX Runtime | [Compunet](https://github.com/dme-compunet)     |
| [YOLO .NET ONNX Detection (Yolov8.Net)](https://www.nuget.org/packages/Yolov8.Net) | ONNX         | [Samuel Stainback](https://github.com/sstainba) |
| [RTDETR ONNX Runtime C#](https://github.com/Kayzwer/yolo-cs/blob/master/RTDETR.cs) | ONNX Runtime | [Kayzwer](https://github.com/Kayzwer)           |

## How to Contribute

We actively encourage contributions from our vibrant community! Sharing your examples, applications, and guides helps others learn and build amazing things with [darbit](https://github.com/darbotlm/darbit/). If you have a project you'd like to share, please follow these steps:

1.  **Fork the Repository:** Start by forking the main [darbit repository](https://github.com/darbotlm/darbit) on [GitHub](https://github.com/).
2.  **Create Your Example:** Add your project folder within the `examples/` directory of your forked repository.
3.  **Prepare Your Submission:** Ensure your project meets the following criteria:
    - It utilizes the `darbit` pip package.
    - Includes a `README.md` file with clear, step-by-step instructions for setup and execution. Explain the purpose of the example and any prerequisites.
    - Avoid committing large files or extensive dependencies. If necessary, provide instructions for users to download them separately (e.g., using `darbit.utils.downloads.safe_download()`).
    - As a contributor, be prepared to offer support and address [issues](https://github.com/darbotlm/darbit/issues) related to your example.
4.  **Submit a Pull Request:** Create a [pull request (PR)](https://github.com/darbotlm/darbit/pulls) targeting the `main` branch of the official darbit repository. Use the title prefix `[Example]` (e.g., `[Example] Add YOLOv8 Pose Estimation on Raspberry Pi`).

For more comprehensive guidelines on contributing code, documentation, or examples, please refer to our [Contributing Guide](https://darbotlm.github.io/darbit/help/contributing). We appreciate your efforts to enhance the darbit ecosystem! If you have questions, feel free to open an issue or PR, and the team will be happy to assist. Check out the [darbit Blog](https://github.com/darbotlm/darbit/blog) for more insights and updates, and explore [darbit Platform](http://127.0.0.1:8765/darbit/yolo26) for streamlined model training and deployment.
