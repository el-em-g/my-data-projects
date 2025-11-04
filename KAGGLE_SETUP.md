# Kaggle API Setup

This project uses the Kaggle API to download datasets. Follow these steps to set it up:

## 1. Get Your Kaggle API Token

1. Go to [Kaggle](https://www.kaggle.com) and sign in (create an account if needed)
2. Click on your profile picture (top right) → Account
3. Scroll down to the "API" section
4. Click "Create New Token"
5. This will download a `kaggle.json` file containing your credentials

## 2. Install the Kaggle API

```bash
pip install kaggle
```

## 3. Set Up Your Credentials

### Option A: Place kaggle.json in the default location (Recommended)

**On Linux/Mac:**
```bash
mkdir -p ~/.kaggle
cp /path/to/downloaded/kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json
```

**On Windows:**
```bash
mkdir %USERPROFILE%\.kaggle
copy C:\path\to\downloaded\kaggle.json %USERPROFILE%\.kaggle\
```

### Option B: Use environment variables

```bash
export KAGGLE_USERNAME=your_username
export KAGGLE_KEY=your_key
```

## 4. Test Your Setup

```bash
kaggle datasets list
```

If this works, you're all set!

## 5. Download the World Happiness Dataset

Run the download script:

```bash
python scripts/download_data.py
```

Or manually:

```bash
kaggle datasets download -d yadiraespinoza/world-happiness-2015-2024 -p data/raw --unzip
```

## Troubleshooting

- **"401 Unauthorized"**: Check your kaggle.json credentials
- **"403 Forbidden"**: You may need to accept the dataset's terms on Kaggle's website first
- **"kaggle: command not found"**: Make sure you've activated your virtual environment and installed the package

## Security Note

- Never commit `kaggle.json` to version control (it's already in .gitignore)
- Keep your API credentials secret
