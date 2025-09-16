# 🎨 Artify: Real-Time Cartoon Image and Video Processing Tool

Artify is an interactive and real-time application that transforms ordinary images and videos into captivating cartoon-style artworks. Built with Python and OpenCV, this tool offers a user-friendly graphical interface (GUI) powered by Tkinter, allowing users to effortlessly apply artistic cartoon effects and save their creations.

Dive into the world of image and video stylization and give your visuals a unique, artistic touch\!

-----

## ✨ Features

  * **Image Cartoonification**: Apply distinct cartoon styles to static images.
      * **Multiple Styles**: Choose between different cartoon algorithms to achieve varied artistic effects.
      * **Image Preview**: View the original image before applying effects.
      * **Save Cartoonified Images**: Export your stylized images for sharing or further use.
  * **Real-time Video Cartoonification**: Process live video streams from your webcam in real time.
      * **Live Preview**: See the cartoon effect applied instantly to your video feed.
      * **Record Cartoon Videos**: Capture and save the cartoonified video stream.
  * **User-Friendly GUI**: Intuitive interface for easy navigation and control.

-----

## 🚀 Getting Started

Follow these instructions to set up and run Artify on your local machine.

### Prerequisites

Ensure you have the following installed:

  * **Python 3.6 or higher**
  * **Tkinter**: Comes pre-installed with most Python distributions.

### Installation

1.  **Clone the Repository (if applicable)**:
    If this project is part of a larger repository, navigate to its directory.

    ```bash
    git clone <your-repo-url> # Replace with your actual repository URL
    cd <your-repo-name>/ArtifyProject # Adjust path as necessary
    ```

2.  **Create a Virtual Environment (Recommended)**:
    It's good practice to use a virtual environment to manage project dependencies.

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: `venv\Scripts\activate`
    ```

3.  **Install Dependencies**:
    All required Python packages are listed in `requirements.txt`.

    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

1.  **Execute the main script**:
    ```bash
    python artify_main.py
    ```
2.  The Artify GUI window will appear. From here, you can:
      * Browse and cartoonify images.
      * Start/Stop real-time video cartoonification.
      * Save your processed images and videos.

-----

## 🛠 Technologies Used

  * **Python**: The core programming language.
  * **OpenCV (`opencv-python`)**: For image and video processing, including the stylization effects.
  * **NumPy**: For efficient numerical operations on image data.
  * **Tkinter**: For building the graphical user interface.
  * **Threading**: To handle real-time video processing without freezing the GUI.

-----

## 🤝 Contributing

We welcome contributions to enhance Artify\! If you have ideas for new features, bug fixes, or improvements, please feel free to:

  * Open an issue
  * Submit a pull request

-----

## 🙏 Acknowledgments

  * Thanks to the OpenCV community for their powerful computer vision library.
  * Inspired by various image processing and GUI development tutorials.

-----
