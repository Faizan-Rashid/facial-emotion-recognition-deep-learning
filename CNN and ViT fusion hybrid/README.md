## sequential vertical stacking architecture 


#### How the Hybrid Technique Works

• Sequential Feature Extraction (CNN First): Unlike parallel models that run a CNN and ViT side-by-side, this design feeds the input image into a CNN backbone first (such as ResNet or MobileNet) to capture local edges, textures, and spatial hierarchies.
• Feature Map Tokenization: Instead of splitting the raw image into standard patches, the model converts the high-level \(H \times W \times C\) feature maps produced by the CNN directly into a sequence of flattened tokens. This lowers the total token count while keeping important spatial links intact.
• Linear Projection and Positional Encoding: The resulting tokens pass through a linear projection layer to match the required embedding dimension, and positional encodings are added so the transformer tracks their spatial positions.
• Lightweight Transformer Encoder: The token sequence enters a compact transformer encoder with multi-head self-attention to learn global relationships across distant parts of the image.
• Efficiency Optimizations: To keep computing costs low for edge and real-time devices, the authors reduce the number of transformer layers, use sparse attention to avoid quadratic complexity, and apply dimensionality reduction to the token embeddings.
• Classification Head: After the transformer layers refine the representations, a classification (CLS) token or global average pooling combines the local and global features into a single vector, which passes through a fully connected Softmax layer for final prediction.
