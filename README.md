# 图片覆盖脚本（输出 JPG）

按你的需求实现了一个脚本：把**图片2**放到**图片1左侧产品展示区域**，并确保目标区域被完整覆盖，输出 JPG。

## 使用方法

```bash
python3 overlay_left_product.py image1.jpg image2.jpg output/result.jpg
```

默认覆盖区域是 `0,80,780,930`（按你提供截图中左侧产品区估算）。

如果你的截图尺寸不同，可手动传区域：

```bash
python3 overlay_left_product.py image1.jpg image2.jpg output/result.jpg --region 0,60,760,920
```

参数格式：`x1,y1,x2,y2`。

## 处理规则

- 对图片2采用**等比缩放 + 居中裁切（cover）**，避免拉伸变形，同时确保左侧产品区被完整覆盖。
- 输出会强制为 JPEG；如果你传入的输出后缀不是 `.jpg/.jpeg`，脚本会自动改成 `.jpg`。
