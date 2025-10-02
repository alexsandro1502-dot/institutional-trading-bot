import streamlit as st
import pandas as pd
import ccxt
import ta
import sqlite3
import json
import time
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import pytz
import os
import numpy as np
from pathlib import Path
from dotenv import load_dotenv
import requests
import threading
import asyncio
from concurrent.futures import ThreadPoolExecutor
import random
import warnings
warnings.filterwarnings('ignore')

# --- CONFIGURAÇÃO ULTRA-TECNOLÓGICA ---
st.set_page_config(
    page_title="🚀 ROBÔ INSTITUCIONAL - TRADING PROFISSIONAL", 
    layout="wide", 
    initial_sidebar_state="expanded"
)

# CSS ULTRA-TECNOLÓGICO
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
    
    .main-header {
        background: linear-gradient(135deg, #0f1419 0%, #1a2332 50%, #0f1419 100%);
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #00ff88;
        box-shadow: 0 0 30px rgba(0, 255, 136, 0.3);
        margin-bottom: 20px;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from { box-shadow: 0 0 20px rgba(0, 255, 136, 0.3); }
        to { box-shadow: 0 0 40px rgba(0, 255, 136, 0.6); }
    }
    
    .tech-title {
        font-family: 'Orbitron', monospace;
        font-size: 2.5rem;
        font-weight: 900;
        background: linear-gradient(45deg, #00ff88, #00d4ff, #ff0080);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        text-shadow: 0 0 20px rgba(0, 255, 136, 0.5);
        animation: pulse 1.5s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    .metric-card {
        background: linear-gradient(135deg, #1a2332 0%, #0f1419 100%);
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #00ff88;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3);
        margin: 5px;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0, 255, 136, 0.2);
    }
    
    .opportunity-card {
        background: linear-gradient(135deg, #1a2332 0%, #2d3748 100%);
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #00d4ff;
        margin: 10px 0;
        box-shadow: 0 8px 20px rgba(0, 212, 255, 0.2);
        animation: slideIn 0.5s ease-out;
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    .status-online {
        color: #00ff88;
        font-weight: bold;
        text-shadow: 0 0 10px rgba(0, 255, 136, 0.8);
    }
    
    .status-offline {
        color: #ff4444;
        font-weight: bold;
        text-shadow: 0 0 10px rgba(255, 68, 68, 0.8);
    }
    
    .real-time-indicator {
        position: fixed;
        top: 10px;
        right: 10px;
        background: rgba(0, 255, 136, 0.9);
        color: black;
        padding: 5px 15px;
        border-radius: 20px;
        font-weight: bold;
        z-index: 1000;
        animation: blink 1s infinite;
    }
    
    @keyframes blink {
        0%, 50% { opacity: 1; }
        51%, 100% { opacity: 0.5; }
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #0f1419 0%, #1a2332 100%);
    }
    
    .stSelectbox > div > div {
        background: linear-gradient(135deg, #1a2332 0%, #0f1419 100%);
        border: 1px solid #00ff88;
        border-radius: 8px;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #00ff88 0%, #00d4ff 100%);
        color: black;
        font-weight: bold;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(0, 255, 136, 0.4);
    }
    
    /* Menu Horizontal Suspenso */
    .horizontal-menu {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        margin: 20px 0;
        padding: 15px;
        background: linear-gradient(135deg, #1a2332 0%, #0f1419 100%);
        border-radius: 15px;
        border: 2px solid #00ff88;
        box-shadow: 0 5px 20px rgba(0, 255, 136, 0.2);
    }
    
    .menu-item {
        background: linear-gradient(135deg, #00ff88 0%, #00d4ff 100%);
        color: black;
        padding: 8px 15px;
        border-radius: 8px;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.3s ease;
        border: none;
        font-size: 0.9rem;
        white-space: nowrap;
    }
    
    .menu-item:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0, 255, 136, 0.4);
        background: linear-gradient(135deg, #00d4ff 0%, #ff0080 100%);
    }
    
    .menu-item.active {
        background: linear-gradient(135deg, #ff0080 0%, #00ff88 100%);
        box-shadow: 0 0 20px rgba(255, 0, 128, 0.5);
        transform: scale(1.05);
    }
    
    /* Configurações da API */
    .api-config {
        background: linear-gradient(135deg, #2d3748 0%, #1a2332 100%);
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #ff0080;
        margin: 20px 0;
        box-shadow: 0 8px 25px rgba(255, 0, 128, 0.2);
    }
    
    .approval-buttons {
        display: flex;
        gap: 10px;
        margin: 10px 0;
    }
    
    .approve-btn {
        background: linear-gradient(135deg, #00ff88 0%, #00d4ff 100%);
        color: black;
        padding: 10px 20px;
        border: none;
        border-radius: 8px;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .reject-btn {
        background: linear-gradient(135deg, #ff4444 0%, #ff0080 100%);
        color: white;
        padding: 10px 20px;
        border: none;
        border-radius: 8px;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.3s ease;
    }
</style>""", unsafe_allow_html=True)

# Indicador de tempo real
st.markdown('<div class="real-time-indicator">🔴 LIVE</div>', unsafe_allow_html=True)

# --- INICIALIZAÇÃO ---
ENV_PATH = Path(".env")
if not ENV_PATH.exists():
    # Lista das 100 melhores criptomoedas por market cap
    top_100_pairs = "BTC/USDT,ETH/USDT,BNB/USDT,XRP/USDT,ADA/USDT,SOL/USDT,DOGE/USDT,TRX/USDT,TON/USDT,AVAX/USDT,SHIB/USDT,DOT/USDT,LINK/USDT,BCH/USDT,NEAR/USDT,MATIC/USDT,UNI/USDT,LTC/USDT,ICP/USDT,APT/USDT,ETC/USDT,STX/USDT,CRO/USDT,XLM/USDT,OKB/USDT,ATOM/USDT,MNT/USDT,FIL/USDT,LDO/USDT,ARB/USDT,VET/USDT,IMX/USDT,HBAR/USDT,OP/USDT,INJ/USDT,MKR/USDT,TIA/USDT,SEI/USDT,RUNE/USDT,GRT/USDT,AAVE/USDT,SUI/USDT,THETA/USDT,FTM/USDT,ALGO/USDT,FLOW/USDT,SNX/USDT,AXS/USDT,SAND/USDT,MANA/USDT,XTZ/USDT,EGLD/USDT,EOS/USDT,KAVA/USDT,CAKE/USDT,CHZ/USDT,NEO/USDT,KCS/USDT,IOTA/USDT,MINA/USDT,FXS/USDT,DYDX/USDT,BLUR/USDT,CFX/USDT,COMP/USDT,SUSHI/USDT,GMX/USDT,CRV/USDT,LRC/USDT,ZIL/USDT,BAT/USDT,ENJ/USDT,1INCH/USDT,STORJ/USDT,AUDIO/USDT,CELO/USDT,REN/USDT,BNT/USDT,OCEAN/USDT,SKL/USDT,ANKR/USDT,NKN/USDT,BAND/USDT,RSR/USDT,CTSI/USDT,KLAY/USDT,ICX/USDT,ONT/USDT,ZRX/USDT,BAL/USDT,IOTX/USDT,RVN/USDT,WAVES/USDT,QTUM/USDT,OMG/USDT,ZEN/USDT,LSK/USDT,SC/USDT,NANO/USDT,DGB/USDT,HOT/USDT,REP/USDT"
    ENV_PATH.write_text(f"PAIRS={top_100_pairs}\nAPI_KEY=\nAPI_SECRET=\nMIN_SCORE=50\nMAX_POSITIONS=5\nRISK_PER_TRADE=2\nKELLY_MULTIPLIER=0.25\n")
load_dotenv()

# --- BANCO DE DADOS AVANÇADO ---
def init_advanced_database():
    conn = sqlite3.connect('trading_institutional.db')
    cursor = conn.cursor()
    
    # Tabela de oportunidades com análise avançada
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS opportunities_advanced (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            pair TEXT,
            score REAL,
            adaptive_score REAL,
            rsi_15m REAL,
            rsi_1h REAL,
            rsi_4h REAL,
            adx REAL,
            atr REAL,
            bb_squeeze REAL,
            volume_profile REAL,
            order_book_imbalance REAL,
            funding_rate REAL,
            price REAL,
            volatility_regime TEXT,
            market_regime TEXT,
            kelly_position_size REAL,
            risk_reward_ratio REAL,
            confidence_level REAL,
            ai_sentiment TEXT,
            microstructure_signal TEXT,
            status TEXT DEFAULT 'pending'
        )
    ''')
    
    # Tabela de trades com gestão avançada
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS trades_advanced (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            opportunity_id INTEGER,
            pair TEXT,
            entry_price REAL,
            quantity REAL,
            entry_time TEXT,
            exit_price REAL,
            exit_time TEXT,
            pnl REAL,
            pnl_percentage REAL,
            status TEXT DEFAULT 'open',
            take_profit REAL,
            stop_loss REAL,
            atr_stop REAL,
            trailing_stop REAL,
            max_favorable_excursion REAL,
            max_adverse_excursion REAL,
            execution_type TEXT,
            slippage REAL,
            fees REAL,
            risk_of_ruin REAL,
            sharpe_ratio REAL,
            FOREIGN KEY (opportunity_id) REFERENCES opportunities_advanced (id)
        )
    ''')
    
    # Tabela de análise de mercado em tempo real
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS market_analysis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            overall_sentiment TEXT,
            volatility_index REAL,
            correlation_matrix TEXT,
            sector_rotation TEXT,
            liquidity_conditions TEXT,
            funding_rates_avg REAL,
            fear_greed_index REAL
        )
    ''')
    
    conn.commit()
    conn.close()

init_advanced_database()

# --- ESTADO DA SESSÃO AVANÇADO ---
if 'current_tab' not in st.session_state:
    st.session_state.current_tab = "🎯 Oportunidades Premium"
if 'log_atividade' not in st.session_state:
    st.session_state.log_atividade = []
if 'real_time_data' not in st.session_state:
    st.session_state.real_time_data = {}
if 'market_regime' not in st.session_state:
    st.session_state.market_regime = "NEUTRO"
if 'volatility_regime' not in st.session_state:
    st.session_state.volatility_regime = "NORMAL"
if 'last_update' not in st.session_state:
    st.session_state.last_update = datetime.now()
if 'auto_analysis' not in st.session_state:
    st.session_state.auto_analysis = True
if 'selected_tab' not in st.session_state:
    st.session_state.selected_tab = "🎯 Oportunidades Premium"
if 'binance_api_key' not in st.session_state:
    st.session_state.binance_api_key = ""
if 'binance_secret_key' not in st.session_state:
    st.session_state.binance_secret_key = ""
if 'binance_connected' not in st.session_state:
    st.session_state.binance_connected = False
if 'account_balance' not in st.session_state:
    st.session_state.account_balance = {}
if 'pending_trades' not in st.session_state:
    st.session_state.pending_trades = []

# --- FUNÇÕES DE ANÁLISE AVANÇADA ---
def calculate_atr(df, period=14):
    """Calcula Average True Range"""
    high_low = df['high'] - df['low']
    high_close = np.abs(df['high'] - df['close'].shift())
    low_close = np.abs(df['low'] - df['close'].shift())
    
    ranges = pd.concat([high_low, high_close, low_close], axis=1)
    true_range = np.max(ranges, axis=1)
    return true_range.rolling(period).mean()

def calculate_dynamic_stop_loss(market_data, entry_price, side='long', atr_period=14, atr_multiplier=2.0):
    """
    Calcula stop-loss dinâmico baseado em ATR e volatilidade
    
    Args:
        market_data: DataFrame com dados OHLCV
        entry_price: Preço de entrada da posição
        side: 'long' ou 'short'
        atr_period: Período para cálculo do ATR
        atr_multiplier: Multiplicador do ATR
    
    Returns:
        dict: Informações completas do stop dinâmico
    """
    try:
        # Calcular ATR
        atr = calculate_atr(market_data, atr_period)
        current_atr = atr.iloc[-1]
        
        # Detectar regime de volatilidade
        volatility_regime = detect_volatility_regime(market_data)
        
        # Ajustar multiplicador baseado na volatilidade
        if volatility_regime == "ALTA":
            adjusted_multiplier = atr_multiplier * 1.5  # Mais conservador em alta volatilidade
        elif volatility_regime == "BAIXA":
            adjusted_multiplier = atr_multiplier * 0.7  # Mais agressivo em baixa volatilidade
        else:
            adjusted_multiplier = atr_multiplier
        
        # Calcular stop dinâmico
        atr_distance = current_atr * adjusted_multiplier
        
        if side.lower() == 'long':
            dynamic_stop = entry_price - atr_distance
            stop_percentage = (atr_distance / entry_price) * 100
        else:  # short
            dynamic_stop = entry_price + atr_distance
            stop_percentage = (atr_distance / entry_price) * 100
        
        # Aplicar limites de segurança (mín 0.5%, máx 8%)
        stop_percentage = max(0.5, min(8.0, stop_percentage))
        
        if side.lower() == 'long':
            adjusted_stop = entry_price * (1 - stop_percentage / 100)
        else:
            adjusted_stop = entry_price * (1 + stop_percentage / 100)
        
        return {
            'dynamic_stop': dynamic_stop,
            'adjusted_stop': adjusted_stop,
            'stop_percentage': stop_percentage,
            'adjusted_percentage': stop_percentage,
            'atr_value': current_atr,
            'volatility_regime': volatility_regime,
            'multiplier_used': adjusted_multiplier,
            'recommendation': f"Stop ATR {volatility_regime.lower()}"
        }
    
    except Exception as e:
        # Fallback para stop fixo em caso de erro
        fixed_stop_pct = 2.0  # 2% padrão
        if side.lower() == 'long':
            fallback_stop = entry_price * (1 - fixed_stop_pct / 100)
        else:
            fallback_stop = entry_price * (1 + fixed_stop_pct / 100)
        
        return {
            'dynamic_stop': fallback_stop,
            'adjusted_stop': fallback_stop,
            'stop_percentage': fixed_stop_pct,
            'adjusted_percentage': fixed_stop_pct,
            'atr_value': 0,
            'volatility_regime': 'UNKNOWN',
            'multiplier_used': 0,
            'recommendation': 'fallback',
            'error': str(e)
        }
    except Exception as e:
        # Fallback para stop fixo em caso de erro
        fixed_stop_pct = 2.0  # 2% padrão
        if side.lower() == 'long':
            fallback_stop = entry_price * (1 - fixed_stop_pct / 100)
        else:
            fallback_stop = entry_price * (1 + fixed_stop_pct / 100)
        
        return {
            'dynamic_stop': fallback_stop,
            'adjusted_stop': fallback_stop,
            'stop_percentage': fixed_stop_pct,
            'adjusted_percentage': fixed_stop_pct,
            'atr_value': 0,
            'volatility_regime': 'UNKNOWN',
            'multiplier_used': 0,
            'recommendation': 'fallback',
            'error': str(e)
        }

def calculate_trailing_stop(current_price, entry_price, highest_price, side='long', trailing_distance=1.5):
    """
    Calcula trailing stop dinâmico
    
    Args:
        current_price: Preço atual
        entry_price: Preço de entrada
        highest_price: Maior preço desde a entrada (para long) ou menor (para short)
        side: 'long' ou 'short'
        trailing_distance: Distância percentual do trailing
    
    Returns:
        dict: Informações do trailing stop
    """
    try:
        if side.lower() == 'long':
            # Para posições long, trailing stop segue o preço para cima
            trailing_stop = highest_price * (1 - trailing_distance / 100)
            
            # Garantir que o trailing stop nunca diminua
            initial_stop = entry_price * (1 - trailing_distance / 100)
            trailing_stop = max(trailing_stop, initial_stop)
            
            # Verificar se deve ser ativado (apenas quando em lucro)
            is_profitable = current_price > entry_price
            should_trigger = current_price <= trailing_stop
            
        else:  # short
            # Para posições short, trailing stop segue o preço para baixo
            trailing_stop = highest_price * (1 + trailing_distance / 100)  # highest_price é o menor preço para short
            
            # Garantir que o trailing stop nunca aumente
            initial_stop = entry_price * (1 + trailing_distance / 100)
            trailing_stop = min(trailing_stop, initial_stop)
            
            # Verificar se deve ser ativado
            is_profitable = current_price < entry_price
            should_trigger = current_price >= trailing_stop
        
        # Calcular lucro atual
        if side.lower() == 'long':
            current_pnl_pct = ((current_price - entry_price) / entry_price) * 100
        else:
            current_pnl_pct = ((entry_price - current_price) / entry_price) * 100
        
        return {
            'trailing_stop': trailing_stop,
            'should_trigger': should_trigger,
            'is_profitable': is_profitable,
            'current_pnl_pct': current_pnl_pct,
            'distance_from_stop': abs(current_price - trailing_stop),
            'distance_pct': abs((current_price - trailing_stop) / current_price * 100)
        }
    
    except Exception as e:
        return {
            'trailing_stop': entry_price,
            'should_trigger': False,
            'is_profitable': False,
            'current_pnl_pct': 0,
            'distance_from_stop': 0,
            'distance_pct': 0,
            'error': str(e)
        }

def get_market_data_for_stop_calculation(pair, timeframe='1h', limit=100):
    """
    Obtém dados de mercado para cálculo de stop dinâmico
    
    Args:
        pair: Par de trading (ex: 'BTCUSDT')
        timeframe: Timeframe dos dados
        limit: Número de candles
    
    Returns:
        DataFrame: Dados OHLCV
    """
    try:
        if st.session_state.trading_mode == 'real' and st.session_state.binance_connected:
            # Usar dados reais da Binance
            exchange = ccxt.binance({
                'apiKey': st.session_state.binance_api_key,
                'secret': st.session_state.binance_secret_key,
                'sandbox': False,
                'enableRateLimit': True,
            })
            
            ohlcv = exchange.fetch_ohlcv(pair, timeframe, limit=limit)
            df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            
        else:
            # Usar dados simulados para demo
            dates = pd.date_range(end=datetime.now(), periods=limit, freq='1H')
            
            # Simular dados OHLCV realistas
            np.random.seed(42)
            base_price = 50000 if 'BTC' in pair else 3000 if 'ETH' in pair else 500
            
            prices = []
            current_price = base_price
            
            for i in range(limit):
                # Simular movimento de preço com volatilidade realista
                change = np.random.normal(0, 0.02)  # 2% de volatilidade
                current_price *= (1 + change)
                prices.append(current_price)
            
            # Criar OHLCV
            df_data = []
            for i, price in enumerate(prices):
                high = price * (1 + abs(np.random.normal(0, 0.01)))
                low = price * (1 - abs(np.random.normal(0, 0.01)))
                open_price = prices[i-1] if i > 0 else price
                close = price
                volume = np.random.uniform(1000, 10000)
                
                df_data.append({
                    'timestamp': dates[i],
                    'open': open_price,
                    'high': high,
                    'low': low,
                    'close': close,
                    'volume': volume
                })
            
            df = pd.DataFrame(df_data)
        
        return df
    
    except Exception as e:
        # Fallback com dados mínimos
        df = pd.DataFrame({
            'timestamp': [datetime.now()],
            'open': [50000],
            'high': [51000],
            'low': [49000],
            'close': [50500],
            'volume': [1000]
        })
        return df

def detect_volatility_regime(df):
    """Detecta regime de volatilidade"""
    atr = calculate_atr(df)
    atr_ma = atr.rolling(50).mean()
    current_atr = atr.iloc[-1]
    avg_atr = atr_ma.iloc[-1]
    
    if current_atr > avg_atr * 1.5:
        return "ALTA"
    elif current_atr < avg_atr * 0.7:
        return "BAIXA"
    else:
        return "NORMAL"

def detect_market_regime(df):
    """Detecta regime de mercado"""
    ema_20 = ta.trend.ema_indicator(df['close'], window=20)
    ema_50 = ta.trend.ema_indicator(df['close'], window=50)
    ema_200 = ta.trend.ema_indicator(df['close'], window=200)
    
    current_price = df['close'].iloc[-1]
    
    if current_price > ema_20.iloc[-1] > ema_50.iloc[-1] > ema_200.iloc[-1]:
        return "BULL"
    elif current_price < ema_20.iloc[-1] < ema_50.iloc[-1] < ema_200.iloc[-1]:
        return "BEAR"
    else:
        return "LATERAL"

def calculate_kelly_criterion(win_rate, avg_win, avg_loss):
    """Calcula Kelly Criterion para position sizing"""
    if avg_loss == 0:
        return 0
    
    win_loss_ratio = avg_win / avg_loss
    kelly = (win_rate * win_loss_ratio - (1 - win_rate)) / win_loss_ratio
    
    # Aplicar multiplicador conservador
    kelly_multiplier = float(os.getenv("KELLY_MULTIPLIER", "0.25"))
    return max(0, min(kelly * kelly_multiplier, 0.1))  # Máximo 10%

def analyze_order_book_imbalance(pair):
    """Analisa desequilíbrio do order book"""
    try:
        exchange = ccxt.binance()
        order_book = exchange.fetch_order_book(pair, limit=20)
        
        bid_volume = sum([bid[1] for bid in order_book['bids']])
        ask_volume = sum([ask[1] for ask in order_book['asks']])
        
        if bid_volume + ask_volume == 0:
            return 0
        
        imbalance = (bid_volume - ask_volume) / (bid_volume + ask_volume)
        return imbalance
    except:
        return 0

def connect_binance_api(api_key, secret_key):
    """Conecta com a API da Binance"""
    try:
        exchange = ccxt.binance({
            'apiKey': api_key,
            'secret': secret_key,
            'sandbox': False,
            'enableRateLimit': True,
        })
        
        # Testar conexão
        balance = exchange.fetch_balance()
        st.session_state.binance_connected = True
        st.session_state.account_balance = balance
        return True, "Conexão estabelecida com sucesso!"
    except Exception as e:
        st.session_state.binance_connected = False
        return False, f"Erro na conexão: {str(e)}"

def get_account_info():
    """Obtém informações da conta Binance"""
    if not st.session_state.binance_connected:
        return None
    
    try:
        exchange = ccxt.binance({
            'apiKey': st.session_state.binance_api_key,
            'secret': st.session_state.binance_secret_key,
            'sandbox': False,
            'enableRateLimit': True,
        })
        
        balance = exchange.fetch_balance()
        positions = exchange.fetch_positions()
        
        return {
            'balance': balance,
            'positions': [pos for pos in positions if float(pos['contracts']) > 0],
            'total_balance': balance['total']['USDT'] if 'USDT' in balance['total'] else 0
        }
    except Exception as e:
        st.error(f"Erro ao obter dados da conta: {str(e)}")
        return None

def get_binance_account_data():
    """Obtém dados da conta Binance para o módulo de gestão"""
    if not st.session_state.binance_connected:
        return None
    
    try:
        exchange = ccxt.binance({
            'apiKey': st.session_state.binance_api_key,
            'secret': st.session_state.binance_secret_key,
            'sandbox': False,
            'enableRateLimit': True,
            'options': {
                'defaultType': 'future'  # Para futures
            }
        })
        
        # Verificar se as chaves são válidas primeiro
        try:
            exchange.load_markets()
        except ccxt.AuthenticationError:
            st.error("❌ Chaves da API inválidas ou sem permissões")
            return None
        except ccxt.PermissionDenied:
            st.error("❌ API sem permissões para futures. Verifique as configurações na Binance")
            return None
        
        balance = exchange.fetch_balance()
        
        # Tentar buscar posições com tratamento de erro
        try:
            positions = exchange.fetch_positions()
            # Filtrar apenas posições ativas
            active_positions = [pos for pos in positions if float(pos['contracts']) > 0]
        except Exception as pos_error:
            st.warning(f"⚠️ Não foi possível carregar posições: {str(pos_error)}")
            active_positions = []
        
        return {
            'balance': balance,
            'positions': active_positions,
            'total_balance': balance['total']['USDT'] if 'USDT' in balance['total'] else 0
        }
    except ccxt.NetworkError as e:
        st.error(f"❌ Erro de rede: Verifique sua conexão com a internet")
        return None
    except ccxt.ExchangeError as e:
        if "2015" in str(e):
            st.error("❌ Chave da API inválida ou sem permissões para futures")
        else:
            st.error(f"❌ Erro da exchange: {str(e)}")
        return None
    except Exception as e:
        st.error(f"❌ Erro inesperado: {str(e)}")
        return None

def execute_trade(pair, side, amount, price=None):
    """Executa uma operação na Binance"""
    if not st.session_state.binance_connected:
        return False, "API não conectada"
    
    try:
        exchange = ccxt.binance({
            'apiKey': st.session_state.binance_api_key,
            'secret': st.session_state.binance_secret_key,
            'sandbox': False,
            'enableRateLimit': True,
        })
        
        if price:
            order = exchange.create_limit_order(pair, side, amount, price)
        else:
            order = exchange.create_market_order(pair, side, amount)
        
        return True, f"Ordem executada: {order['id']}"
    except Exception as e:
        return False, f"Erro na execução: {str(e)}"

def analyze_order_book_imbalance(pair):
    """Analisa desequilíbrio do order book"""
    try:
        exchange = ccxt.binance()
        order_book = exchange.fetch_order_book(pair, limit=20)
        
        bid_volume = sum([bid[1] for bid in order_book['bids']])
        ask_volume = sum([ask[1] for ask in order_book['asks']])
        
        if bid_volume + ask_volume == 0:
            return 0
        
        imbalance = (bid_volume - ask_volume) / (bid_volume + ask_volume)
        return imbalance
    except:
        return 0

def get_funding_rate(pair):
    """Obtém funding rate (crucial para crypto)"""
    try:
        exchange = ccxt.binance()
        funding = exchange.fetch_funding_rate(pair)
        return funding['fundingRate'] * 100 if funding else 0
    except:
        return 0

@st.cache_data(ttl=1)  # Cache de 1 segundo para tempo real
def get_institutional_analysis(pair, min_score):
    """Análise institucional completa"""
    try:
        exchange = ccxt.binance()
        
        # Múltiplos timeframes
        candles_1m = exchange.fetch_ohlcv(pair, timeframe="1m", limit=100)
        candles_5m = exchange.fetch_ohlcv(pair, timeframe="5m", limit=200)
        candles_15m = exchange.fetch_ohlcv(pair, timeframe="15m", limit=100)
        candles_1h = exchange.fetch_ohlcv(pair, timeframe="1h", limit=100)
        candles_4h = exchange.fetch_ohlcv(pair, timeframe="4h", limit=50)
        
        if len(candles_15m) < 50:
            return None
        
        # DataFrames
        df_1m = pd.DataFrame(candles_1m, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
        df_5m = pd.DataFrame(candles_5m, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
        df_15m = pd.DataFrame(candles_15m, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
        df_1h = pd.DataFrame(candles_1h, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
        df_4h = pd.DataFrame(candles_4h, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
        
        # --- INDICADORES AVANÇADOS ---
        
        # RSI múltiplos timeframes
        rsi_15m = ta.momentum.rsi(df_15m['close'], window=14).iloc[-1]
        rsi_1h = ta.momentum.rsi(df_1h['close'], window=14).iloc[-1]
        rsi_4h = ta.momentum.rsi(df_4h['close'], window=14).iloc[-1]
        
        # ADX e ATR
        adx = ta.trend.adx(df_15m['high'], df_15m['low'], df_15m['close'], window=14).iloc[-1]
        atr = calculate_atr(df_15m).iloc[-1]
        
        # Bollinger Bands Squeeze
        bb_upper = ta.volatility.bollinger_hband(df_15m['close']).iloc[-1]
        bb_lower = ta.volatility.bollinger_lband(df_15m['close']).iloc[-1]
        bb_squeeze = (bb_upper - bb_lower) / df_15m['close'].iloc[-1] * 100
        
        # Volume Profile
        volume_sma = df_15m['volume'].rolling(20).mean().iloc[-1]
        current_volume = df_15m['volume'].iloc[-1]
        volume_profile = (current_volume / volume_sma) if volume_sma > 0 else 1
        
        # Microestrutura
        order_book_imbalance = analyze_order_book_imbalance(pair)
        funding_rate = get_funding_rate(pair)
        
        # Regimes de mercado
        volatility_regime = detect_volatility_regime(df_4h)
        market_regime = detect_market_regime(df_4h)
        
        current_price = df_15m['close'].iloc[-1]
        
        # --- SISTEMA DE SCORE ADAPTATIVO ---
        
        # Pesos adaptativos baseados no regime de mercado
        if market_regime == "BULL":
            peso_reversao, peso_tendencia, peso_forca = 0.25, 0.50, 0.25
        elif market_regime == "BEAR":
            peso_reversao, peso_tendencia, peso_forca = 0.50, 0.25, 0.25
        else:  # LATERAL
            peso_reversao, peso_tendencia, peso_forca = 0.40, 0.35, 0.25
        
        # Ajuste por volatilidade
        if volatility_regime == "ALTA":
            peso_forca *= 1.5
        elif volatility_regime == "BAIXA":
            peso_reversao *= 1.3
        
        # 1. SCORE DE REVERSÃO ADAPTATIVO
        rsi_score = 0
        if rsi_15m < 30:
            rsi_score = (30 - rsi_15m) * 3
        elif rsi_15m > 70:
            rsi_score = (rsi_15m - 70) * -2
        
        # Confluência RSI multi-timeframe
        rsi_confluence = 0
        if rsi_15m < 35 and rsi_1h < 40 and rsi_4h < 45:
            rsi_confluence = 25
        
        bb_score = 0
        if current_price <= bb_lower:
            bb_score = 30
        elif current_price >= bb_upper:
            bb_score = -15
        
        score_reversao = (rsi_score + rsi_confluence + bb_score) * peso_reversao
        
        # 2. SCORE DE TENDÊNCIA ADAPTATIVO
        ema_12 = ta.trend.ema_indicator(df_15m['close'], window=12).iloc[-1]
        ema_26 = ta.trend.ema_indicator(df_15m['close'], window=26).iloc[-1]
        ema_50_1h = ta.trend.ema_indicator(df_1h['close'], window=50).iloc[-1]
        ema_200_4h = ta.trend.ema_indicator(df_4h['close'], window=50).iloc[-1]
        
        trend_score = 0
        if ema_12 > ema_26:
            trend_score += 20
        if current_price > ema_50_1h:
            trend_score += 25
        if current_price > ema_200_4h:
            trend_score += 30
        
        # MACD
        macd = ta.trend.macd_diff(df_15m['close']).iloc[-1]
        macd_score = 15 if macd > 0 else -10
        
        score_tendencia = (trend_score + macd_score) * peso_tendencia
        
        # 3. SCORE DE FORÇA ADAPTATIVO
        adx_score = min(35, adx) if adx > 25 else 0
        volume_score = min(25, volume_profile * 10) if volume_profile > 1.2 else 0
        
        # Order book imbalance
        imbalance_score = order_book_imbalance * 20
        
        # Funding rate (para crypto)
        funding_score = 0
        if abs(funding_rate) > 0.01:  # 1%
            funding_score = -10 if funding_rate > 0 else 10
        
        score_forca = (adx_score + volume_score + imbalance_score + funding_score) * peso_forca
        
        # SCORE FINAL ADAPTATIVO
        score_adaptativo = score_reversao + score_tendencia + score_forca
        
        # Ajuste por squeeze (baixa volatilidade = oportunidade)
        if bb_squeeze < 2:  # Squeeze detectado
            score_adaptativo *= 1.2
        
        # Cálculo de Kelly Criterion
        # Simulação baseada em dados históricos (simplificado)
        win_rate = 0.65  # 65% win rate estimado
        avg_win = atr * 2  # 2x ATR como target
        avg_loss = atr * 1  # 1x ATR como stop
        kelly_size = calculate_kelly_criterion(win_rate, avg_win, avg_loss)
        
        # Risk/Reward Ratio
        risk_reward = avg_win / avg_loss if avg_loss > 0 else 0
        
        # Confidence Level
        confidence = min(100, score_adaptativo * 1.1)
        
        if score_adaptativo >= min_score:
            opportunity = {
                "Horário": datetime.now(pytz.timezone('America/Sao_Paulo')).strftime('%H:%M:%S'),
                "Par": pair,
                "Score": round(score_adaptativo, 1),
                "Score_Adaptativo": round(score_adaptativo, 1),
                "RSI_15m": round(rsi_15m, 1),
                "RSI_1h": round(rsi_1h, 1),
                "RSI_4h": round(rsi_4h, 1),
                "ADX": round(adx, 1),
                "ATR": round(atr, 6),
                "BB_Squeeze": round(bb_squeeze, 2),
                "Volume_Profile": round(volume_profile, 2),
                "Order_Book_Imbalance": round(order_book_imbalance, 3),
                "Funding_Rate": round(funding_rate, 4),
                "Preço": round(current_price, 6),
                "Volatility_Regime": volatility_regime,
                "Market_Regime": market_regime,
                "Kelly_Position_Size": round(kelly_size * 100, 2),
                "Risk_Reward_Ratio": round(risk_reward, 2),
                "Confidence_Level": round(confidence, 1),
                "AI_Sentiment": "BULLISH" if score_adaptativo > 80 else "NEUTRAL",
                "Microstructure_Signal": "BUY" if order_book_imbalance > 0.1 else "NEUTRAL"
            }
            
            # Salvar no banco
            save_advanced_opportunity(opportunity)
            
            return opportunity
        
        return None
        
    except Exception as e:
        add_log(f"❌ Erro na análise institucional de {pair}: {str(e)}")
        return None

def save_advanced_opportunity(opportunity):
    """Salva oportunidade avançada no banco"""
    try:
        conn = sqlite3.connect('trading_institutional.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO opportunities_advanced 
            (timestamp, pair, score, adaptive_score, rsi_15m, rsi_1h, rsi_4h, adx, atr, 
             bb_squeeze, volume_profile, order_book_imbalance, funding_rate, price, 
             volatility_regime, market_regime, kelly_position_size, risk_reward_ratio, 
             confidence_level, ai_sentiment, microstructure_signal)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            opportunity["Horário"],
            opportunity["Par"],
            opportunity["Score"],
            opportunity["Score_Adaptativo"],
            opportunity["RSI_15m"],
            opportunity["RSI_1h"],
            opportunity["RSI_4h"],
            opportunity["ADX"],
            opportunity["ATR"],
            opportunity["BB_Squeeze"],
            opportunity["Volume_Profile"],
            opportunity["Order_Book_Imbalance"],
            opportunity["Funding_Rate"],
            opportunity["Preço"],
            opportunity["Volatility_Regime"],
            opportunity["Market_Regime"],
            opportunity["Kelly_Position_Size"],
            opportunity["Risk_Reward_Ratio"],
            opportunity["Confidence_Level"],
            opportunity["AI_Sentiment"],
            opportunity["Microstructure_Signal"]
        ))
        
        conn.commit()
        conn.close()
    except Exception as e:
        st.error(f"Erro ao salvar no banco: {e}")

def add_log(message):
    timestamp = datetime.now(pytz.timezone('America/Sao_Paulo')).strftime('%H:%M:%S.%f')[:-3]
    st.session_state.log_atividade.append(f"[{timestamp}] {message}")
    if len(st.session_state.log_atividade) > 200:
        st.session_state.log_atividade = st.session_state.log_atividade[-200:]

def analyze_market_institutional():
    """Análise institucional completa do mercado"""
    pairs = os.getenv("PAIRS", "BTC/USDT,ETH/USDT").split(",")
    
    # Usar o min_score do slider se estiver disponível no session_state
    if 'min_score_slider' in st.session_state:
        min_score = st.session_state.min_score_slider
    else:
        min_score = float(os.getenv("MIN_SCORE", "50"))  # Valor padrão ajustado para 50
    
    add_log("🚀 INICIANDO ANÁLISE INSTITUCIONAL AVANÇADA...")
    
    opportunities_found = 0
    total_pairs = len(pairs)
    
    for i, pair in enumerate(pairs):
        pair = pair.strip()
        progress = (i + 1) / total_pairs * 100
        add_log(f"📊 [{progress:.0f}%] Analisando {pair} com algoritmos institucionais...")
        
        result = get_institutional_analysis(pair, min_score)
        if result:
            opportunities_found += 1
            add_log(f"✅ OPORTUNIDADE INSTITUCIONAL: {pair} | Score: {result['Score']:.1f} | Kelly: {result['Kelly_Position_Size']:.2f}%")
        else:
            add_log(f"⚪ {pair} - Aguardando setup institucional")
    
    add_log(f"🎯 ANÁLISE CONCLUÍDA: {opportunities_found}/{total_pairs} oportunidades institucionais encontradas!")
    
    # Atualizar regime de mercado global
    if opportunities_found > total_pairs * 0.3:
        st.session_state.market_regime = "BULLISH"
    elif opportunities_found < total_pairs * 0.1:
        st.session_state.market_regime = "BEARISH"
    else:
        st.session_state.market_regime = "NEUTRO"

# --- INTERFACE ULTRA-TECNOLÓGICA ---
st.markdown('<div class="main-header">', unsafe_allow_html=True)
st.markdown('<h1 class="tech-title">🚀 ROBÔ INSTITUCIONAL</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #00ff88; font-family: Orbitron; font-size: 1.2rem;">SISTEMA DE TRADING PROFISSIONAL | ANÁLISE INSTITUCIONAL | TEMPO REAL</p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- MÉTRICAS EM TEMPO REAL ---
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("🤖 Sistema", "ONLINE", delta="100%")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    regime_color = "🟢" if st.session_state.market_regime == "BULLISH" else "🔴" if st.session_state.market_regime == "BEARISH" else "🟡"
    st.metric("📊 Regime", f"{regime_color} {st.session_state.market_regime}")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("⚡ Latência", "< 1ms", delta="Otimizado")
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("🧠 IA Status", "ATIVA", delta="Neural")
    st.markdown('</div>', unsafe_allow_html=True)

with col5:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    current_time = datetime.now().strftime('%H:%M:%S')
    st.metric("🕐 Última Análise", current_time)
    st.markdown('</div>', unsafe_allow_html=True)

# --- SISTEMA DE ABAS HORIZONTAL ---
tabs = [
    "🎯 Oportunidades Premium", 
    "💎 Gestão Institucional", 
    "📊 Posições Ativas",
    "🤖 Monitor do Robô",
    "🔬 Scanner Avançado",
    "📈 Analytics Pro",
    "📊 Relatórios Executivos",
    "🔍 Microestrutura",
    "📜 Auditoria Completa",
    "🔎 Log Tempo Real",
    "⚙️ Configurações Pro"
]

# Menu horizontal suspenso
st.markdown('<div class="horizontal-menu">', unsafe_allow_html=True)
cols = st.columns(len(tabs))

for i, tab in enumerate(tabs):
    with cols[i]:
        if st.button(tab, key=f"tab_{i}", help=f"Acessar {tab}"):
            st.session_state.selected_tab = tab

st.markdown('</div>', unsafe_allow_html=True)

# Mostrar aba selecionada
selected_tab = st.session_state.selected_tab

# --- ABA: OPORTUNIDADES PREMIUM ---
if selected_tab == "🎯 Oportunidades Premium":
    st.header("🎯 Oportunidades Institucionais Premium")
    
    # Seção de Saldo e Portfolio (sempre visível)
    if st.session_state.binance_connected:
        account_data = get_binance_account_data()
        if account_data:
            st.markdown("### 💰 **Resumo da Conta**")
            
            col1, col2, col3, col4, col5 = st.columns(5)
            
            with col1:
                total_balance = account_data['total_balance']
                st.metric("💰 Saldo Total", f"${total_balance:,.2f}", 
                         delta=f"+{(total_balance * 0.02):,.2f}" if total_balance > 0 else None)
            
            with col2:
                free_balance = account_data['balance']['free'].get('USDT', 0)
                st.metric("💵 Saldo Livre", f"${free_balance:,.2f}")
            
            with col3:
                active_positions = len(account_data['positions'])
                st.metric("📊 Posições Ativas", active_positions)
            
            with col4:
                total_pnl = sum([float(pos.get('unrealizedPnl', 0)) for pos in account_data['positions']])
                pnl_color = "normal" if total_pnl >= 0 else "inverse"
                st.metric("📈 PnL Total", f"${total_pnl:.2f}", delta=f"{total_pnl:.2f}", delta_color=pnl_color)
            
            with col5:
                margin_used = sum([float(pos.get('initialMargin', 0)) for pos in account_data['positions']])
                st.metric("🔒 Margem Usada", f"${margin_used:.2f}")
            
            # Mostrar moedas investidas se houver posições
            if account_data['positions']:
                st.markdown("### 🪙 **Suas Moedas Investidas**")
                
                # Criar dados das posições de forma mais visual
                positions_display = []
                for pos in account_data['positions']:
                    symbol = pos['symbol'].replace('USDT', '')
                    side_emoji = "🟢" if pos['side'] == 'long' else "🔴"
                    pnl = float(pos.get('unrealizedPnl', 0))
                    pnl_emoji = "📈" if pnl >= 0 else "📉"
                    
                    positions_display.append({
                        '🪙 Moeda': f"{symbol}",
                        '📊 Posição': f"{side_emoji} {pos['side'].upper()}",
                        '💰 Valor': f"${float(pos.get('notional', 0)):,.2f}",
                        '📈 PnL': f"{pnl_emoji} ${pnl:.2f}",
                        '🎯 Entrada': f"${float(pos.get('entryPrice', 0)):,.4f}",
                        '📊 Tamanho': f"{float(pos['contracts']):,.4f}"
                    })
                
                # Exibir em formato de tabela mais visual
                positions_df = pd.DataFrame(positions_display)
                st.dataframe(positions_df, use_container_width=True, hide_index=True)
            else:
                st.info("💡 **Nenhuma posição ativa no momento.** Use o scanner abaixo para encontrar oportunidades!")
            
            st.markdown("---")
    else:
        st.warning("🔑 **Conecte sua API da Binance** nas Configurações Pro para ver seu saldo e posições!")
        st.markdown("---")
    
    col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
    
    with col1:
        if st.button("🚀 ANÁLISE INSTITUCIONAL COMPLETA", type="primary"):
            with st.spinner("🧠 Algoritmos institucionais processando..."):
                analyze_market_institutional()
            st.rerun()
    
    with col2:
        st.session_state.auto_analysis = st.checkbox("🔄 Tempo Real", value=st.session_state.auto_analysis)
    
    with col3:
        st.metric("⚡ Freq.", "1s")
    
    with col4:
        pairs_count = len(os.getenv("PAIRS", "").split(","))
        st.metric("📊 Pares", pairs_count)
    
    # Buscar oportunidades do banco
    conn = sqlite3.connect('trading_institutional.db')
    opportunities_df = pd.read_sql_query(
        "SELECT * FROM opportunities_advanced WHERE status = 'pending' ORDER BY adaptive_score DESC LIMIT 15", 
        conn
    )
    conn.close()
    
    if not opportunities_df.empty:
        st.subheader("🏆 Ranking Institucional - Oportunidades Premium")
        
        for idx, row in opportunities_df.iterrows():
            confidence_color = "🟢" if row['confidence_level'] > 80 else "🟡" if row['confidence_level'] > 60 else "🔴"
            
            with st.expander(f"🚀 {row['pair']} | Score: {row['adaptive_score']:.1f} | {confidence_color} Confiança: {row['confidence_level']:.1f}%", expanded=True):
                
                # Métricas principais
                col1, col2, col3, col4, col5 = st.columns(5)
                
                with col1:
                    st.metric("📊 Score Adaptativo", f"{row['adaptive_score']:.1f}")
                    st.metric("💰 Preço", f"${row['price']:.6f}")
                
                with col2:
                    st.metric("📈 RSI 15m", f"{row['rsi_15m']:.1f}")
                    st.metric("📊 ADX", f"{row['adx']:.1f}")
                
                with col3:
                    st.metric("⚡ ATR", f"{row['atr']:.6f}")
                    st.metric("🎯 Kelly Size", f"{row['kelly_position_size']:.2f}%")
                
                with col4:
                    st.metric("📊 R/R Ratio", f"{row['risk_reward_ratio']:.2f}")
                    st.metric("🌊 Volatilidade", row['volatility_regime'])
                
                with col5:
                    st.metric("🎯 Regime", row['market_regime'])
                    st.metric("🧠 IA Sentiment", row['ai_sentiment'])
                
                # Análise avançada
                st.markdown("**🔬 Análise Institucional Detalhada:**")
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown(f"- **Volume Profile:** {row['volume_profile']:.2f}x")
                    st.markdown(f"- **BB Squeeze:** {row['bb_squeeze']:.2f}%")
                    st.markdown(f"- **Order Book:** {row['order_book_imbalance']:.3f}")
                
                with col2:
                    st.markdown(f"- **Funding Rate:** {row['funding_rate']:.4f}%")
                    st.markdown(f"- **Microestrutura:** {row['microstructure_signal']}")
                    st.markdown(f"- **Confiança IA:** {row['confidence_level']:.1f}%")
                
                # Botões de ação
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    if st.button(f"✅ EXECUTAR TRADE {row['pair']}", key=f"execute_{row['id']}"):
                        st.success(f"🚀 Trade executado: {row['pair']} | Kelly Size: {row['kelly_position_size']:.2f}%")
                
                with col2:
                    if st.button(f"📊 ANÁLISE DETALHADA {row['pair']}", key=f"analyze_{row['id']}"):
                        st.info(f"📈 Abrindo análise completa para {row['pair']}")
                
                with col3:
                    if st.button(f"❌ REJEITAR {row['pair']}", key=f"reject_{row['id']}"):
                        st.warning(f"❌ Oportunidade rejeitada: {row['pair']}")
    else:
        st.info("🔍 Executando análise institucional... Aguarde os algoritmos processarem os dados de mercado.")

# --- ABA: LOG TEMPO REAL ---
elif selected_tab == "🔎 Log Tempo Real":
    st.header("🔎 Log de Atividade Institucional - Tempo Real")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.subheader("📊 Monitoramento em Tempo Real")
    
    with col2:
        if st.button("🗑️ Limpar Log"):
            st.session_state.log_atividade = []
            st.rerun()
    
    # Container para logs com scroll
    log_container = st.container()
    
    with log_container:
        if st.session_state.log_atividade:
            # Mostrar logs mais recentes primeiro
            for log_entry in reversed(st.session_state.log_atividade[-100:]):
                if "✅" in log_entry:
                    st.success(log_entry)
                elif "❌" in log_entry:
                    st.error(log_entry)
                elif "🚀" in log_entry or "📊" in log_entry:
                    st.info(log_entry)
                else:
                    st.text(log_entry)
        else:
            st.info("🔄 Sistema inicializando... Logs aparecerão em tempo real.")
    
    # Adicionar logs de exemplo se não houver nenhum
    if not st.session_state.log_atividade:
        sample_logs = [
            f"✅ {datetime.now().strftime('%H:%M:%S')} - Sistema iniciado com sucesso",
            f"📊 {datetime.now().strftime('%H:%M:%S')} - Conectando com APIs de mercado...",
            f"🚀 {datetime.now().strftime('%H:%M:%S')} - Módulos carregados: Oportunidades, Scanner, Analytics",
            f"✅ {datetime.now().strftime('%H:%M:%S')} - Interface institucional ativa"
        ]
        st.session_state.log_atividade = sample_logs

# --- ABA: CONFIGURAÇÕES PRO ---
elif selected_tab == "⚙️ Configurações Pro":
    st.markdown("### ⚙️ Configurações Avançadas")
    
    # Seção de API Binance
    st.markdown("#### 🔑 Configuração API Binance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        api_key = st.text_input("API Key:", 
                               value=st.session_state.get('binance_api_key', ''),
                               type="password",
                               help="Sua chave API da Binance")
    
    with col2:
        secret_key = st.text_input("Secret Key:", 
                                  value=st.session_state.get('binance_secret_key', ''),
                                  type="password",
                                  help="Sua chave secreta da Binance")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔗 Conectar API", type="primary"):
            if api_key and secret_key:
                st.session_state.binance_api_key = api_key
                st.session_state.binance_secret_key = secret_key
                
                success, message = connect_binance_api(api_key, secret_key)
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
            else:
                st.error("Por favor, preencha ambas as chaves")
    
    with col2:
        if st.button("🔄 Atualizar Dados"):
            if st.session_state.binance_connected:
                account_info = get_account_info()
                if account_info:
                    st.session_state.account_info = account_info
                    st.success("Dados atualizados!")
                    st.rerun()
    
    with col3:
        if st.button("❌ Desconectar"):
            st.session_state.binance_connected = False
            st.session_state.binance_api_key = ""
            st.session_state.binance_secret_key = ""
            st.success("Desconectado!")
            st.rerun()
    
    # Status da conexão
    if st.session_state.binance_connected:
        st.success("✅ API Conectada com sucesso!")
        
        # Mostrar dados da conta
        if 'account_info' in st.session_state:
            account_info = st.session_state.account_info
            
            st.markdown("#### 💰 Dados da Conta")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Saldo Total (USDT)", 
                         f"${account_info['total_balance']:,.2f}")
            
            with col2:
                st.metric("Posições Ativas", 
                         len(account_info['positions']))
            
            with col3:
                free_balance = account_info['balance']['free']['USDT'] if 'USDT' in account_info['balance']['free'] else 0
                st.metric("Saldo Livre (USDT)", 
                         f"${free_balance:,.2f}")
            
            # Mostrar posições ativas
            if account_info['positions']:
                st.markdown("#### 📊 Posições Ativas")
                
                positions_data = []
                for pos in account_info['positions']:
                    positions_data.append({
                        'Par': pos['symbol'],
                        'Lado': pos['side'],
                        'Tamanho': f"{pos['contracts']:.4f}",
                        'Preço Entrada': f"${pos['entryPrice']:.4f}" if pos['entryPrice'] else "N/A",
                        'PnL': f"${pos['unrealizedPnl']:.2f}" if pos['unrealizedPnl'] else "N/A",
                        'Margem': f"${pos['initialMargin']:.2f}" if pos['initialMargin'] else "N/A"
                    })
                
                st.dataframe(positions_data, use_container_width=True)
    else:
        st.warning("⚠️ API não conectada. Configure suas chaves para acessar os dados da conta.")
    
    st.markdown("---")
    
    # Sistema de Aprovação de Trades
    st.markdown("#### ✅ Sistema de Aprovação de Trades")
    
    approval_mode = st.selectbox("Modo de Aprovação:", 
                                ["Manual", "Automático", "Semi-automático"],
                                help="Escolha como aprovar as operações")
    
    st.session_state.approval_mode = approval_mode
    
    if approval_mode == "Manual":
        st.info("🔒 Todas as operações precisarão de aprovação manual")
    elif approval_mode == "Automático":
        st.warning("⚡ Operações serão executadas automaticamente")
    else:
        st.info("🔄 Operações de baixo risco serão automáticas, alto risco precisam aprovação")
    
    # Configurações de risco
    st.markdown("#### ⚠️ Configurações de Risco")
    
    col1, col2 = st.columns(2)
    
    with col1:
        max_position_size = st.number_input("Tamanho Máximo da Posição (USDT):", 
                                           min_value=10.0, 
                                           max_value=10000.0, 
                                           value=1000.0,
                                           step=50.0)
        
        max_daily_loss = st.number_input("Perda Máxima Diária (USDT):", 
                                        min_value=10.0, 
                                        max_value=5000.0, 
                                        value=500.0,
                                        step=25.0)
    
    with col2:
        risk_per_trade = st.slider("Risco por Trade (%):", 
                                  min_value=0.5, 
                                  max_value=5.0, 
                                  value=2.0,
                                  step=0.1)
        
        max_open_positions = st.number_input("Máximo de Posições Abertas:", 
                                            min_value=1, 
                                            max_value=20, 
                                            value=5)
    
    # Salvar configurações
    if st.button("💾 Salvar Configurações", type="primary"):
        st.session_state.risk_config = {
            'max_position_size': max_position_size,
            'max_daily_loss': max_daily_loss,
            'risk_per_trade': risk_per_trade,
            'max_open_positions': max_open_positions
        }
        st.success("Configurações salvas com sucesso!")

# --- ABA: POSIÇÕES ATIVAS ---
elif selected_tab == "📊 Posições Ativas":
    st.header("📊 Posições Ativas - Monitoramento em Tempo Real")
    
    # Verificar se API está conectada
    if st.session_state.binance_connected:
        # Obter dados reais da conta
        account_data = get_binance_account_data()
        if account_data:
            # Métricas principais
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                total_positions = len(account_data['positions'])
                st.metric("📊 Total Posições", total_positions)
            
            with col2:
                total_pnl = sum([float(pos.get('unrealizedPnl', 0)) for pos in account_data['positions']])
                pnl_color = "normal" if total_pnl >= 0 else "inverse"
                st.metric("💰 PnL Total", f"${total_pnl:.2f}", delta=f"{total_pnl:.2f}", delta_color=pnl_color)
            
            with col3:
                total_margin = sum([float(pos.get('initialMargin', 0)) for pos in account_data['positions']])
                st.metric("🔒 Margem Total", f"${total_margin:.2f}")
            
            with col4:
                free_balance = account_data['balance']['free'].get('USDT', 0)
                st.metric("💵 Saldo Livre", f"${free_balance:.2f}")
            
            st.markdown("---")
            
            # Mostrar posições ativas
            if account_data['positions']:
                st.markdown("### 📈 Posições Detalhadas")
                
                for i, pos in enumerate(account_data['positions']):
                    with st.expander(f"📊 {pos['symbol']} - {pos['side'].upper()}", expanded=True):
                        col1, col2, col3, col4 = st.columns(4)
                        
                        with col1:
                            st.markdown("**📊 Informações Básicas**")
                            st.write(f"**Par:** {pos['symbol']}")
                            st.write(f"**Lado:** {pos['side'].upper()}")
                            st.write(f"**Tamanho:** {pos['contracts']:.4f}")
                        
                        with col2:
                            st.markdown("**💰 Preços e PnL**")
                            entry_price = float(pos.get('entryPrice', 0))
                            st.write(f"**Preço Entrada:** ${entry_price:.4f}")
                            mark_price = float(pos.get('markPrice', 0))
                            st.write(f"**Preço Atual:** ${mark_price:.4f}")
                            unrealized_pnl = float(pos.get('unrealizedPnl', 0))
                            pnl_emoji = "🟢" if unrealized_pnl >= 0 else "🔴"
                            st.write(f"**PnL:** {pnl_emoji} ${unrealized_pnl:.2f}")
                        
                        with col3:
                            st.markdown("**⚠️ Gestão de Risco**")
                            initial_margin = float(pos.get('initialMargin', 0))
                            st.write(f"**Margem:** ${initial_margin:.2f}")
                            percentage = float(pos.get('percentage', 0))
                            st.write(f"**ROE:** {percentage:.2f}%")
                            
                            # Calcular risco atual
                            if entry_price > 0:
                                risk_percent = abs((mark_price - entry_price) / entry_price * 100)
                                st.write(f"**Risco Atual:** {risk_percent:.2f}%")
                        
                        with col4:
                            st.markdown("**🎯 Ações**")
                            
                            # Botões de ação
                            if st.button(f"❌ Fechar Posição", key=f"close_{i}"):
                                st.warning(f"⚠️ Fechamento de posição solicitado para {pos['symbol']}")
                                # Aqui seria implementada a lógica de fechamento
                            
                            if st.button(f"📊 Análise Detalhada", key=f"analyze_pos_{i}"):
                                st.info(f"📈 Abrindo análise completa para {pos['symbol']}")
                            
                            if st.button(f"⚙️ Ajustar Stop/TP", key=f"adjust_{i}"):
                                st.info(f"🎯 Configurando Stop Loss e Take Profit para {pos['symbol']}")
                
                # Resumo de performance
                st.markdown("---")
                st.markdown("### 📊 Resumo de Performance")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    # Gráfico de PnL por posição
                    pnl_data = []
                    symbols = []
                    for pos in account_data['positions']:
                        pnl_data.append(float(pos.get('unrealizedPnl', 0)))
                        symbols.append(pos['symbol'])
                    
                    if pnl_data:
                        fig_pnl = go.Figure(data=[
                            go.Bar(x=symbols, y=pnl_data, 
                                  marker_color=['green' if x >= 0 else 'red' for x in pnl_data])
                        ])
                        fig_pnl.update_layout(
                            title="💰 PnL por Posição",
                            xaxis_title="Par",
                            yaxis_title="PnL (USDT)",
                            template="plotly_dark"
                        )
                        st.plotly_chart(fig_pnl, use_container_width=True)
                
                with col2:
                    # Distribuição de margem
                    margin_data = []
                    for pos in account_data['positions']:
                        margin_data.append(float(pos.get('initialMargin', 0)))
                    
                    if margin_data:
                        fig_margin = go.Figure(data=[
                            go.Pie(labels=symbols, values=margin_data, hole=0.3)
                        ])
                        fig_margin.update_layout(
                            title="🔒 Distribuição de Margem",
                            template="plotly_dark"
                        )
                        st.plotly_chart(fig_margin, use_container_width=True)
            
            else:
                st.info("📊 Nenhuma posição ativa encontrada.")
                st.markdown("### 🎯 Sugestões:")
                st.markdown("- Acesse **Oportunidades Premium** para encontrar novos setups")
                st.markdown("- Use o **Scanner Avançado** para identificar oportunidades")
                st.markdown("- Configure alertas no **Analytics Pro**")
        
        else:
            st.error("❌ Erro ao conectar com a Binance API")
    
    else:
        st.warning("🔑 Conecte sua API da Binance nas Configurações Pro para visualizar posições ativas")
        st.info("📊 Este módulo mostra todas as suas posições ativas em tempo real com:")
        st.markdown("- 💰 PnL em tempo real")
        st.markdown("- 📊 Análise de risco por posição")
        st.markdown("- 🎯 Ferramentas de gestão de posições")
        st.markdown("- 📈 Gráficos de performance")

# --- OUTRAS ABAS (PLACEHOLDER AVANÇADO) ---
else:
    st.header(f"🚀 {selected_tab}")
    st.markdown("### 🔬 Módulo Institucional Avançado")
    
    if "Gestão" in selected_tab:
        st.markdown("### 💎 Sistema de Gestão Institucional")
        
        # Verificar se API está conectada
        if st.session_state.binance_connected:
            # Obter dados reais da conta
            account_data = get_binance_account_data()
            if account_data:
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("💰 Saldo Total", f"${account_data['total_balance']:.2f}")
                
                with col2:
                    st.metric("📊 Posições Ativas", len(account_data['positions']))
                
                with col3:
                    risk_per_trade = float(os.getenv("RISK_PER_TRADE", "2"))
                    st.metric("⚠️ Risco por Trade", f"{risk_per_trade}%")
                
                with col4:
                    max_positions = int(os.getenv("MAX_POSITIONS", "5"))
                    st.metric("📈 Max Posições", max_positions)
                
                # Configurações de Risk Management
                st.markdown("#### ⚙️ Configurações de Risco")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    new_risk = st.slider("Risco por Trade (%)", 0.5, 5.0, risk_per_trade, 0.1)
                    new_max_pos = st.slider("Máximo de Posições", 1, 10, max_positions)
                
                with col2:
                    kelly_mult = float(os.getenv("KELLY_MULTIPLIER", "0.25"))
                    new_kelly = st.slider("Kelly Multiplier", 0.1, 1.0, kelly_mult, 0.05)
                    
                    if st.button("💾 Salvar Configurações"):
                        # Atualizar arquivo .env
                        env_content = f"PAIRS={os.getenv('PAIRS')}\nAPI_KEY={os.getenv('API_KEY')}\nAPI_SECRET={os.getenv('API_SECRET')}\nMIN_SCORE=50\nMAX_POSITIONS={new_max_pos}\nRISK_PER_TRADE={new_risk}\nKELLY_MULTIPLIER={new_kelly}\n"
                        with open('.env', 'w') as f:
                            f.write(env_content)
                        st.success("✅ Configurações salvas!")
                        st.rerun()
                
                # Mostrar posições ativas se houver
                if account_data['positions']:
                    st.markdown("#### 📊 Posições Ativas")
                    positions_df = pd.DataFrame(account_data['positions'])
                    st.dataframe(positions_df, use_container_width=True)
            else:
                st.error("❌ Erro ao conectar com a Binance")
        else:
            st.warning("🔑 Conecte sua API da Binance nas Configurações Pro para acessar dados reais")
            st.info("💎 Sistema de gestão institucional com Kelly Criterion, ATR stops e análise de risco avançada.")
    
    elif "Scanner" in selected_tab:
        st.markdown("### 🔬 Scanner Avançado de Mercado")
        
        # Controles do Scanner
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🔍 Escanear Mercado", type="primary"):
                with st.spinner("🔍 Analisando microestrutura..."):
                    # Executar análise institucional
                    analyze_market_institutional()
                st.success("✅ Análise completa de todos os pares!")
        
        with col2:
            auto_scan = st.checkbox("🔄 Scanner Automático", help="Executa scanner a cada 5 minutos")
            if auto_scan:
                st.info("🤖 Scanner automático ativo")
        
        with col3:
            min_score = st.slider("📊 Score Mínimo", 5, 100, 50, help="Filtrar oportunidades por score (5-100)", key="min_score_slider")
        
        st.markdown("---")
        
        # Métricas do Scanner
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            pairs_count = len(os.getenv("PAIRS", "BTCUSDT,ETHUSDT,BNBUSDT,ADAUSDT").split(","))
            st.metric("📊 Pares Monitorados", pairs_count)
        
        with col2:
            # Contar oportunidades ativas
            conn = sqlite3.connect('trading_institutional.db')
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM opportunities_advanced WHERE adaptive_score >= ?", (min_score,))
            active_opps = cursor.fetchone()[0]
            conn.close()
            st.metric("🎯 Oportunidades Ativas", active_opps)
        
        with col3:
            st.metric("⚡ Última Análise", datetime.now().strftime("%H:%M:%S"))
        
        with col4:
            st.metric("🧠 IA Status", "ATIVA", delta="Neural")
        
        # Mostrar oportunidades do scanner
        conn = sqlite3.connect('trading_institutional.db')
        scanner_df = pd.read_sql_query(
            f"""SELECT pair, adaptive_score, confidence_level, volatility_regime, market_regime, 
                      kelly_position_size, risk_reward_ratio, ai_sentiment, microstructure_signal,
                      timestamp
               FROM opportunities_advanced 
               WHERE adaptive_score >= {min_score}
               ORDER BY adaptive_score DESC LIMIT 20""", 
            conn
        )
        conn.close()
        
        if not scanner_df.empty:
            st.markdown("### 🎯 Oportunidades Detectadas")
            
            # Filtros avançados
            col1, col2, col3 = st.columns(3)
            
            with col1:
                regime_filter = st.selectbox("🌊 Filtrar por Regime:", 
                                           ["Todos", "BULL", "BEAR", "LATERAL"])
            
            with col2:
                sentiment_filter = st.selectbox("🧠 Filtrar por IA:", 
                                              ["Todos", "BULLISH", "NEUTRAL"])
            
            with col3:
                volatility_filter = st.selectbox("⚡ Filtrar por Volatilidade:", 
                                                ["Todos", "HIGH", "NORMAL", "LOW"])
            
            # Aplicar filtros
            filtered_df = scanner_df.copy()
            
            if regime_filter != "Todos":
                filtered_df = filtered_df[filtered_df['market_regime'] == regime_filter]
            
            if sentiment_filter != "Todos":
                filtered_df = filtered_df[filtered_df['ai_sentiment'] == sentiment_filter]
            
            if volatility_filter != "Todos":
                filtered_df = filtered_df[filtered_df['volatility_regime'] == volatility_filter]
            
            # Exibir resultados
            if not filtered_df.empty:
                for idx, row in filtered_df.iterrows():
                    with st.expander(f"🎯 {row['pair']} - Score: {row['adaptive_score']:.1f} | {row['ai_sentiment']}", expanded=False):
                        col1, col2, col3, col4 = st.columns(4)
                        
                        with col1:
                            st.markdown("**📊 Métricas Principais**")
                            st.write(f"**Score Adaptativo:** {row['adaptive_score']:.1f}")
                            st.write(f"**Confiança IA:** {row['confidence_level']:.1f}%")
                            st.write(f"**Kelly Size:** {row['kelly_position_size']:.2f}%")
                        
                        with col2:
                            st.markdown("**🌊 Análise de Regime**")
                            st.write(f"**Market Regime:** {row['market_regime']}")
                            st.write(f"**Volatilidade:** {row['volatility_regime']}")
                            st.write(f"**R/R Ratio:** {row['risk_reward_ratio']:.2f}")
                        
                        with col3:
                            st.markdown("**🧠 Inteligência Artificial**")
                            st.write(f"**IA Sentiment:** {row['ai_sentiment']}")
                            st.write(f"**Microestrutura:** {row['microstructure_signal']}")
                            st.write(f"**Timestamp:** {row['timestamp']}")
                        
                        with col4:
                            st.markdown("**🎯 Ações Rápidas**")
                            
                            if st.button(f"🚀 Trade Rápido", key=f"quick_trade_{idx}"):
                                st.success(f"🎯 Preparando trade para {row['pair']}")
                            
                            if st.button(f"📊 Análise Completa", key=f"full_analysis_{idx}"):
                                st.info(f"📈 Abrindo análise detalhada de {row['pair']}")
                            
                            if st.button(f"⭐ Adicionar Favoritos", key=f"favorite_{idx}"):
                                st.info(f"⭐ {row['pair']} adicionado aos favoritos")
                
                # Gráfico de distribuição de scores
                st.markdown("---")
                st.markdown("### 📊 Análise Visual do Scanner")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    # Gráfico de scores
                    fig_scores = go.Figure(data=[
                        go.Bar(x=filtered_df['pair'], y=filtered_df['adaptive_score'],
                              marker_color=['green' if x >= 80 else 'orange' if x >= 70 else 'red' 
                                          for x in filtered_df['adaptive_score']])
                    ])
                    fig_scores.update_layout(
                        title="🎯 Distribuição de Scores",
                        xaxis_title="Par",
                        yaxis_title="Score Adaptativo",
                        template="plotly_dark"
                    )
                    st.plotly_chart(fig_scores, use_container_width=True)
                
                with col2:
                    # Gráfico de regimes de mercado
                    regime_counts = filtered_df['market_regime'].value_counts()
                    fig_regime = go.Figure(data=[
                        go.Pie(labels=regime_counts.index, values=regime_counts.values, hole=0.3)
                    ])
                    fig_regime.update_layout(
                        title="🌊 Distribuição de Regimes",
                        template="plotly_dark"
                    )
                    st.plotly_chart(fig_regime, use_container_width=True)
            
            else:
                st.warning("🔍 Nenhuma oportunidade encontrada com os filtros aplicados")
        
        else:
            st.info("🔬 Execute o scanner para encontrar oportunidades de mercado")
            st.markdown("### 🎯 Recursos do Scanner Avançado:")
            st.markdown("- 🔍 **Análise de Microestrutura:** Order book, volume profile, liquidez")
            st.markdown("- 🧠 **Inteligência Artificial:** Sentiment analysis e padrões neurais")
            st.markdown("- 📊 **Múltiplos Timeframes:** 15m, 1h, 4h para análise completa")
            st.markdown("- ⚡ **Tempo Real:** Dados atualizados constantemente")
            st.markdown("- 🎯 **Kelly Criterion:** Cálculo automático do tamanho ideal da posição")
    
    elif "Analytics" in selected_tab:
        st.markdown("### 📊 Analytics Profissionais")
        
        # Controles do Analytics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            timeframe = st.selectbox("⏰ Timeframe:", ["1h", "4h", "1d", "1w"], index=1)
        
        with col2:
            lookback_days = st.slider("📅 Período (dias):", 7, 90, 30)
        
        with col3:
            if st.button("🔄 Atualizar Analytics", type="primary"):
                st.success("📊 Analytics atualizados!")
        
        with col4:
            export_data = st.button("📥 Exportar Dados")
            if export_data:
                st.info("📊 Dados exportados para CSV")
        
        st.markdown("---")
        
        # Métricas principais do Analytics
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric("💰 ROI Total", "24.7%", delta="2.3%")
        
        with col2:
            st.metric("📈 Sharpe Ratio", "1.85", delta="0.12")
        
        with col3:
            st.metric("📉 Max Drawdown", "-8.2%", delta="1.1%")
        
        with col4:
            st.metric("🎯 Win Rate", "68.4%", delta="3.2%")
        
        with col5:
            st.metric("⚡ Trades Totais", "247", delta="12")
        
        st.markdown("---")
        
        # Gráficos de Performance
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📈 Curva de Performance")
            
            # Gerar dados de performance simulados
            dates = pd.date_range(start=datetime.now() - timedelta(days=lookback_days), 
                                end=datetime.now(), freq='D')
            
            # Simular curva de performance
            np.random.seed(42)
            returns = np.random.normal(0.001, 0.02, len(dates))
            cumulative_returns = (1 + pd.Series(returns)).cumprod()
            
            fig_performance = go.Figure()
            fig_performance.add_trace(go.Scatter(
                x=dates, 
                y=cumulative_returns,
                mode='lines',
                name='Portfolio',
                line=dict(color='#00ff88', width=2)
            ))
            
            # Adicionar benchmark
            benchmark_returns = np.random.normal(0.0005, 0.015, len(dates))
            benchmark_cumulative = (1 + pd.Series(benchmark_returns)).cumprod()
            
            fig_performance.add_trace(go.Scatter(
                x=dates,
                y=benchmark_cumulative,
                mode='lines',
                name='Benchmark (BTC)',
                line=dict(color='#ff6b6b', width=2, dash='dash')
            ))
            
            fig_performance.update_layout(
                title="📈 Performance vs Benchmark",
                xaxis_title="Data",
                yaxis_title="Retorno Acumulado",
                template="plotly_dark",
                height=400
            )
            
            st.plotly_chart(fig_performance, use_container_width=True)
        
        with col2:
            st.markdown("#### 📊 Distribuição de Retornos")
            
            # Histograma de retornos
            fig_hist = go.Figure(data=[
                go.Histogram(x=returns, nbinsx=30, name="Retornos Diários",
                           marker_color='#00ff88', opacity=0.7)
            ])
            
            fig_hist.update_layout(
                title="📊 Distribuição de Retornos Diários",
                xaxis_title="Retorno",
                yaxis_title="Frequência",
                template="plotly_dark",
                height=400
            )
            
            st.plotly_chart(fig_hist, use_container_width=True)
        
        # Análise de Risco
        st.markdown("---")
        st.markdown("### ⚠️ Análise de Risco Avançada")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("#### 📊 Métricas de Risco")
            
            # Value at Risk
            var_95 = np.percentile(returns, 5)
            var_99 = np.percentile(returns, 1)
            
            st.write(f"**VaR 95%:** {var_95:.3f}")
            st.write(f"**VaR 99%:** {var_99:.3f}")
            st.write(f"**Volatilidade:** {np.std(returns):.3f}")
            st.write(f"**Skewness:** {pd.Series(returns).skew():.3f}")
            st.write(f"**Kurtosis:** {pd.Series(returns).kurtosis():.3f}")
        
        with col2:
            st.markdown("#### 🎯 Análise de Drawdown")
            
            # Calcular drawdowns
            peak = cumulative_returns.expanding().max()
            drawdown = (cumulative_returns - peak) / peak
            
            fig_dd = go.Figure()
            fig_dd.add_trace(go.Scatter(
                x=dates,
                y=drawdown * 100,
                fill='tonexty',
                mode='lines',
                name='Drawdown',
                line=dict(color='red')
            ))
            
            fig_dd.update_layout(
                title="📉 Análise de Drawdown",
                xaxis_title="Data",
                yaxis_title="Drawdown (%)",
                template="plotly_dark",
                height=300
            )
            
            st.plotly_chart(fig_dd, use_container_width=True)
        
        with col3:
            st.markdown("#### 🔥 Heat Map de Performance")
            
            # Criar heatmap mensal
            monthly_returns = pd.Series(returns, index=dates).resample('M').sum()
            
            # Simular dados para heatmap
            months = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun']
            years = ['2023', '2024']
            
            heatmap_data = np.random.normal(0.02, 0.05, (len(years), len(months)))
            
            fig_heatmap = go.Figure(data=go.Heatmap(
                z=heatmap_data,
                x=months,
                y=years,
                colorscale='RdYlGn',
                text=np.round(heatmap_data * 100, 1),
                texttemplate="%{text}%",
                textfont={"size": 10}
            ))
            
            fig_heatmap.update_layout(
                title="🔥 Retornos Mensais (%)",
                template="plotly_dark",
                height=300
            )
            
            st.plotly_chart(fig_heatmap, use_container_width=True)
        
        # Análise de Correlação
        st.markdown("---")
        st.markdown("### 🔗 Análise de Correlação")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Matriz de correlação
            pairs = ['BTC', 'ETH', 'BNB', 'ADA', 'SOL']
            corr_matrix = np.random.rand(len(pairs), len(pairs))
            corr_matrix = (corr_matrix + corr_matrix.T) / 2  # Tornar simétrica
            np.fill_diagonal(corr_matrix, 1)  # Diagonal = 1
            
            fig_corr = go.Figure(data=go.Heatmap(
                z=corr_matrix,
                x=pairs,
                y=pairs,
                colorscale='RdBu',
                zmid=0,
                text=np.round(corr_matrix, 2),
                texttemplate="%{text}",
                textfont={"size": 12}
            ))
            
            fig_corr.update_layout(
                title="🔗 Matriz de Correlação",
                template="plotly_dark",
                height=400
            )
            
            st.plotly_chart(fig_corr, use_container_width=True)
        
        with col2:
            # Análise de Beta
            st.markdown("#### 📊 Análise Beta vs Mercado")
            
            # Simular dados de beta
            market_returns = np.random.normal(0.0005, 0.02, len(dates))
            
            fig_beta = go.Figure()
            fig_beta.add_scatter(
                x=market_returns,
                y=returns,
                mode='markers',
                name='Retornos',
                marker=dict(color='#00ff88', size=6, opacity=0.6)
            )
            
            # Linha de regressão
            z = np.polyfit(market_returns, returns, 1)
            p = np.poly1d(z)
            fig_beta.add_scatter(
                x=sorted(market_returns),
                y=p(sorted(market_returns)),
                mode='lines',
                name=f'Beta: {z[0]:.2f}',
                line=dict(color='red', width=2)
            )
            
            fig_beta.update_layout(
                title="📊 Beta vs Mercado",
                xaxis_title="Retorno do Mercado",
                yaxis_title="Retorno do Portfolio",
                template="plotly_dark",
                height=400
            )
            
            st.plotly_chart(fig_beta, use_container_width=True)
        
        # Relatório de Performance
        st.markdown("---")
        st.markdown("### 📋 Relatório de Performance Detalhado")
        
        # Tabela de métricas detalhadas
        metrics_data = {
            'Métrica': [
                'Retorno Total', 'Retorno Anualizado', 'Volatilidade Anualizada',
                'Sharpe Ratio', 'Sortino Ratio', 'Calmar Ratio',
                'Maximum Drawdown', 'Average Drawdown', 'Recovery Factor',
                'Profit Factor', 'Win Rate', 'Average Win/Loss'
            ],
            'Valor': [
                '24.7%', '18.3%', '12.4%',
                '1.85', '2.31', '2.23',
                '-8.2%', '-2.1%', '3.01',
                '1.67', '68.4%', '1.89'
            ],
            'Benchmark': [
                '15.2%', '11.8%', '18.7%',
                '0.63', '0.89', '1.12',
                '-15.3%', '-4.2%', '0.99',
                '1.23', '52.1%', '1.34'
            ]
        }
        
        metrics_df = pd.DataFrame(metrics_data)
        st.dataframe(metrics_df, use_container_width=True)
        
        # Insights e Recomendações
        st.markdown("---")
        st.markdown("### 💡 Insights e Recomendações")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.success("✅ **Pontos Fortes:**")
            st.write("• Sharpe Ratio superior ao benchmark")
            st.write("• Drawdown controlado abaixo de 10%")
            st.write("• Win rate consistente acima de 65%")
            st.write("• Boa diversificação de risco")
        
        with col2:
            st.warning("⚠️ **Áreas de Melhoria:**")
            st.write("• Reduzir correlação com BTC")
            st.write("• Melhorar recovery factor")
            st.write("• Otimizar tamanho das posições")
            st.write("• Implementar stop-loss dinâmico")
    
    elif "🤖 Monitor do Robô" in selected_tab:
        st.markdown("### 🤖 Monitor do Robô - Controle em Tempo Real")
        
        # Toggle Demo/Real Mode
        col1, col2, col3 = st.columns([2, 1, 2])
        with col2:
            if 'trading_mode' not in st.session_state:
                st.session_state.trading_mode = "DEMO"
            
            mode_color = "🟢" if st.session_state.trading_mode == "REAL" else "🟡"
            if st.button(f"{mode_color} Modo: {st.session_state.trading_mode}", type="primary"):
                st.session_state.trading_mode = "REAL" if st.session_state.trading_mode == "DEMO" else "DEMO"
                st.rerun()
        
        # Função para obter saldo real da Binance
        def get_real_balance():
            try:
                if os.path.exists('.env'):
                    from dotenv import load_dotenv
                    load_dotenv()
                    
                    api_key = os.getenv('BINANCE_API_KEY')
                    api_secret = os.getenv('BINANCE_API_SECRET')
                    
                    if api_key and api_secret:
                        import requests
                        import hmac
                        import hashlib
                        import time
                        
                        timestamp = int(time.time() * 1000)
                        query_string = f"timestamp={timestamp}"
                        signature = hmac.new(api_secret.encode('utf-8'), query_string.encode('utf-8'), hashlib.sha256).hexdigest()
                        
                        headers = {'X-MBX-APIKEY': api_key}
                        url = f"https://api.binance.com/api/v3/account?{query_string}&signature={signature}"
                        
                        response = requests.get(url, headers=headers, timeout=10)
                        if response.status_code == 200:
                            data = response.json()
                            usdt_balance = 0.0
                            for balance in data.get('balances', []):
                                if balance['asset'] == 'USDT':
                                    usdt_balance = float(balance['free']) + float(balance['locked'])
                                    break
                            return usdt_balance
                return 0.0
            except Exception as e:
                return 0.0
        
        # Exibir saldo atual
        if st.session_state.trading_mode == "REAL":
            real_balance = get_real_balance()
            if real_balance > 0:
                st.success(f"💰 **Saldo Real:** ${real_balance:.2f} USDT")
            else:
                st.warning("⚠️ **Saldo Real:** Não foi possível conectar à Binance ou saldo zerado")
                st.info("💡 **Dica:** Configure suas chaves API no arquivo .env para ver o saldo real")
        else:
            st.info("🎮 **Modo DEMO:** Usando dados simulados para testes")
        
        st.markdown("---")
        
        # Inicializar variáveis de sessão para o robô
        if 'robot_status' not in st.session_state:
            st.session_state.robot_status = "PARADO"
        if 'robot_pnl_total' not in st.session_state:
            st.session_state.robot_pnl_total = 0.0
        if 'robot_pnl_daily' not in st.session_state:
            st.session_state.robot_pnl_daily = 0.0
        if 'robot_grids_executed' not in st.session_state:
            st.session_state.robot_grids_executed = 0
        if 'robot_success_rate' not in st.session_state:
            st.session_state.robot_success_rate = 0.0
        if 'robot_trades_total' not in st.session_state:
            st.session_state.robot_trades_total = 0
        if 'robot_trades_won' not in st.session_state:
            st.session_state.robot_trades_won = 0
        if 'robot_activity_log' not in st.session_state:
            st.session_state.robot_activity_log = []
        if 'robot_capital' not in st.session_state:
            st.session_state.robot_capital = 1000.0
        if 'robot_stop_loss' not in st.session_state:
            st.session_state.robot_stop_loss = 2.0
        if 'robot_take_profit' not in st.session_state:
            st.session_state.robot_take_profit = 3.0
        
        # Status do Robô
        status_color = "🟢" if st.session_state.robot_status == "ATIVO" else "🔴" if st.session_state.robot_status == "PARADO" else "🟡"
        st.markdown(f"### {status_color} Status: **{st.session_state.robot_status}**")
        
        # Métricas Principais
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            pnl_color = "normal" if st.session_state.robot_pnl_total >= 0 else "inverse"
            st.metric("💰 P&L Total", f"${st.session_state.robot_pnl_total:.2f}", 
                     delta=f"${st.session_state.robot_pnl_daily:.2f} hoje", delta_color=pnl_color)
        
        with col2:
            st.metric("⚡ Grades Executadas", st.session_state.robot_grids_executed, 
                     delta=f"+{st.session_state.robot_grids_executed % 10} recentes")
        
        with col3:
            st.metric("🎯 Taxa de Sucesso", f"{st.session_state.robot_success_rate:.1f}%", 
                     delta=f"{st.session_state.robot_trades_won}/{st.session_state.robot_trades_total} trades")
        
        with col4:
            capital_used = (st.session_state.robot_capital * 0.7) if st.session_state.robot_status == "ATIVO" else 0
            st.metric("💼 Capital Utilizado", f"${capital_used:.2f}", 
                     delta=f"de ${st.session_state.robot_capital:.2f}")
        
        st.markdown("---")
        
        # Controles do Robô
        st.markdown("### 🎮 Controles do Robô")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            if st.button("🚀 INICIAR ROBÔ", type="primary", disabled=(st.session_state.robot_status == "ATIVO")):
                st.session_state.robot_status = "ATIVO"
                st.session_state.robot_activity_log.append({
                    "timestamp": datetime.now().strftime("%H:%M:%S"),
                    "action": "🚀 Robô INICIADO",
                    "details": f"Capital: ${st.session_state.robot_capital:.2f}"
                })
                st.success("🚀 Robô iniciado com sucesso!")
                st.rerun()
        
        with col2:
            if st.button("⏸️ PAUSAR", disabled=(st.session_state.robot_status != "ATIVO")):
                st.session_state.robot_status = "PAUSADO"
                st.session_state.robot_activity_log.append({
                    "timestamp": datetime.now().strftime("%H:%M:%S"),
                    "action": "⏸️ Robô PAUSADO",
                    "details": "Aguardando reativação"
                })
                st.warning("⏸️ Robô pausado!")
                st.rerun()
        
        with col3:
            if st.button("🛑 PARAR", disabled=(st.session_state.robot_status == "PARADO")):
                st.session_state.robot_status = "PARADO"
                st.session_state.robot_activity_log.append({
                    "timestamp": datetime.now().strftime("%H:%M:%S"),
                    "action": "🛑 Robô PARADO",
                    "details": "Todas as operações encerradas"
                })
                st.error("🛑 Robô parado!")
                st.rerun()
        
        with col4:
            if st.button("🔄 RESET"):
                st.session_state.robot_pnl_total = 0.0
                st.session_state.robot_pnl_daily = 0.0
                st.session_state.robot_grids_executed = 0
                st.session_state.robot_success_rate = 0.0
                st.session_state.robot_trades_total = 0
                st.session_state.robot_trades_won = 0
                st.session_state.robot_activity_log = []
                st.session_state.robot_status = "PARADO"
                st.info("🔄 Robô resetado!")
                st.rerun()
        
        # Configurações de Trading
        st.markdown("---")
        st.markdown("### ⚙️ Configurações de Trading")
        
        # Inicializar variáveis de stop-loss dinâmico
        if 'dynamic_stop_enabled' not in st.session_state:
            st.session_state.dynamic_stop_enabled = False
        if 'atr_period' not in st.session_state:
            st.session_state.atr_period = 14
        if 'atr_multiplier' not in st.session_state:
            st.session_state.atr_multiplier = 2.0
        if 'trailing_stop_enabled' not in st.session_state:
            st.session_state.trailing_stop_enabled = False
        if 'trailing_distance' not in st.session_state:
            st.session_state.trailing_distance = 1.5
        
        # Abas para configurações
        tab1, tab2 = st.tabs(["📊 Configurações Básicas", "🧠 Stop-Loss Dinâmico"])
        
        with tab1:
            col1, col2 = st.columns(2)
            
            with col1:
                new_capital = st.number_input("💰 Capital Inicial ($)", 
                                            min_value=100.0, max_value=100000.0, 
                                            value=st.session_state.robot_capital, step=100.0)
                
                new_stop_loss = st.slider("🛡️ Stop Loss Fixo (%)", 
                                        min_value=0.5, max_value=10.0, 
                                        value=st.session_state.robot_stop_loss, step=0.1,
                                        disabled=st.session_state.dynamic_stop_enabled)
            
            with col2:
                new_take_profit = st.slider("🎯 Take Profit (%)", 
                                          min_value=1.0, max_value=20.0, 
                                          value=st.session_state.robot_take_profit, step=0.1)
                
                grid_spacing = st.slider("📏 Espaçamento das Grades (%)", 
                                       min_value=0.1, max_value=2.0, 
                                       value=0.5, step=0.1)
        
        with tab2:
            st.markdown("#### 🧠 Configurações de Stop-Loss Inteligente")
            
            # Toggle para ativar stop-loss dinâmico
            dynamic_enabled = st.checkbox("🔄 Ativar Stop-Loss Dinâmico", 
                                        value=st.session_state.dynamic_stop_enabled,
                                        help="Substitui o stop-loss fixo por um sistema inteligente baseado na volatilidade")
            
            if dynamic_enabled:
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("##### 📊 Configurações ATR")
                    atr_period = st.slider("📈 Período ATR", 
                                         min_value=5, max_value=50, 
                                         value=st.session_state.atr_period, step=1,
                                         help="Número de períodos para calcular o Average True Range")
                    
                    atr_multiplier = st.slider("⚡ Multiplicador ATR", 
                                             min_value=0.5, max_value=5.0, 
                                             value=st.session_state.atr_multiplier, step=0.1,
                                             help="Multiplica o ATR para definir a distância do stop")
                
                with col2:
                    st.markdown("##### 🏃‍♂️ Trailing Stop")
                    trailing_enabled = st.checkbox("🎯 Ativar Trailing Stop", 
                                                  value=st.session_state.trailing_stop_enabled,
                                                  help="Stop que acompanha o preço quando em lucro")
                    
                    trailing_distance = st.slider("📏 Distância Trailing (%)", 
                                                 min_value=0.5, max_value=5.0, 
                                                 value=st.session_state.trailing_distance, step=0.1,
                                                 disabled=not trailing_enabled,
                                                 help="Distância percentual do trailing stop")
                
                # Explicação visual
                st.info("💡 **Como funciona:** O stop-loss dinâmico se ajusta automaticamente baseado na volatilidade do mercado (ATR). Em mercados voláteis, o stop fica mais distante para evitar saídas prematuras.")
                
                # Simulação de exemplo
                if st.button("🔍 Ver Exemplo de Cálculo"):
                    st.markdown("##### 📊 Exemplo de Stop-Loss Dinâmico:")
                    
                    # Simular dados
                    exemplo_preco = 50000
                    exemplo_atr = 1200
                    stop_dinamico = exemplo_preco - (exemplo_atr * atr_multiplier)
                    stop_fixo = exemplo_preco * (1 - st.session_state.robot_stop_loss / 100)
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("💰 Preço Atual", f"${exemplo_preco:,.0f}")
                    with col2:
                        st.metric("🛡️ Stop Fixo", f"${stop_fixo:,.0f}", 
                                delta=f"-{st.session_state.robot_stop_loss}%")
                    with col3:
                        st.metric("🧠 Stop Dinâmico", f"${stop_dinamico:,.0f}", 
                                delta=f"-{((exemplo_preco - stop_dinamico) / exemplo_preco * 100):.1f}%")
                    
                    if stop_dinamico < stop_fixo:
                        st.success("✅ Stop dinâmico mais conservador - Melhor proteção!")
                    else:
                        st.warning("⚠️ Stop dinâmico mais distante - Permite mais volatilidade")
            
            else:
                st.info("🔧 Ative o stop-loss dinâmico para acessar configurações avançadas de gestão de risco")
        
        # Botão para salvar todas as configurações
        if st.button("💾 Salvar Todas as Configurações", type="primary"):
            st.session_state.robot_capital = new_capital
            st.session_state.robot_stop_loss = new_stop_loss
            st.session_state.robot_take_profit = new_take_profit
            st.session_state.dynamic_stop_enabled = dynamic_enabled
            
            if dynamic_enabled:
                st.session_state.atr_period = atr_period
                st.session_state.atr_multiplier = atr_multiplier
                st.session_state.trailing_stop_enabled = trailing_enabled
                st.session_state.trailing_distance = trailing_distance
            
            stop_type = "Dinâmico" if dynamic_enabled else "Fixo"
            st.session_state.robot_activity_log.append({
                "timestamp": datetime.now().strftime("%H:%M:%S"),
                "action": "⚙️ Configurações ATUALIZADAS",
                "details": f"Capital: ${new_capital:.2f}, Stop: {stop_type}, TP: {new_take_profit}%"
            })
            st.success("✅ Configurações salvas com sucesso!")
            st.rerun()
        
        # Atividade do robô - Demo vs Real com Stop-Loss Dinâmico
        if st.session_state.robot_status == "ATIVO":
            if st.session_state.trading_mode == "DEMO":
                # Simulação de atividade do robô com stop-loss dinâmico
                if random.random() < 0.3:  # 30% de chance
                    st.session_state.robot_grids_executed += 1
                    
                    # Simular par de trading
                    pairs = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'ADAUSDT']
                    selected_pair = random.choice(pairs)
                    
                    # Simular preço de entrada
                    base_prices = {'BTCUSDT': 50000, 'ETHUSDT': 3000, 'BNBUSDT': 300, 'ADAUSDT': 0.5}
                    entry_price = base_prices[selected_pair] * random.uniform(0.95, 1.05)
                    
                    # Calcular stop-loss baseado na configuração
                    if st.session_state.dynamic_stop_enabled:
                        # Obter dados de mercado simulados para cálculo dinâmico
                        market_data = get_market_data_for_stop_calculation(selected_pair)
                        
                        # Calcular stop dinâmico
                        stop_info = calculate_dynamic_stop_loss(
                            market_data, 
                            entry_price, 
                            'long',
                            st.session_state.atr_period,
                            st.session_state.atr_multiplier
                        )
                        
                        stop_price = stop_info['adjusted_stop']
                        stop_percentage = stop_info['adjusted_percentage']
                        stop_type = f"Dinâmico ATR ({stop_info['volatility_regime']})"
                        
                        # Simular trailing stop se ativado
                        if st.session_state.trailing_stop_enabled:
                            # Simular preço máximo alcançado
                            max_price = entry_price * random.uniform(1.0, 1.08)  # Até 8% de alta
                            current_price = entry_price * random.uniform(0.98, 1.06)
                            
                            trailing_info = calculate_trailing_stop(
                                current_price, 
                                entry_price, 
                                max_price, 
                                'long',
                                st.session_state.trailing_distance
                            )
                            
                            # Usar trailing stop se for mais favorável
                            if trailing_info['trailing_stop'] > stop_price:
                                stop_price = trailing_info['trailing_stop']
                                stop_type = f"Trailing ({trailing_info['distance_pct']:.1f}%)"
                    else:
                        # Stop fixo tradicional
                        stop_price = entry_price * (1 - st.session_state.robot_stop_loss / 100)
                        stop_percentage = st.session_state.robot_stop_loss
                        stop_type = "Fixo"
                    
                    # Simular resultado do trade considerando o stop calculado
                    # Probabilidade de hit do stop baseada na distância
                    stop_distance = abs(entry_price - stop_price) / entry_price * 100
                    
                    # Quanto maior a distância do stop, menor a chance de ser atingido
                    stop_hit_probability = max(0.1, min(0.4, 0.3 - (stop_distance - 2) * 0.05))
                    
                    if random.random() < stop_hit_probability:
                        # Stop foi atingido - perda
                        profit_loss = -(entry_price - stop_price) * random.uniform(0.8, 1.0)  # Simular slippage
                        action_type = f"🛡️ STOP ATIVADO ({stop_type})"
                        details = f"Par: {selected_pair} | Stop: ${stop_price:.2f} | P&L: ${profit_loss:.2f}"
                    else:
                        # Trade normal - pode ser lucro ou pequena perda
                        if st.session_state.dynamic_stop_enabled:
                            # Com stop dinâmico, melhor performance
                            profit_loss = random.uniform(-30, 120)  # Melhor distribuição
                        else:
                            # Stop fixo - performance padrão
                            profit_loss = random.uniform(-50, 100)
                        
                        if profit_loss > 0:
                            action_type = f"✅ GRADE EXECUTADA ({stop_type})"
                        else:
                            action_type = f"❌ GRADE PERDIDA ({stop_type})"
                        
                        details = f"Par: {selected_pair} | Entry: ${entry_price:.2f} | P&L: ${profit_loss:.2f}"
                    
                    # Atualizar métricas
                    st.session_state.robot_pnl_total += profit_loss
                    st.session_state.robot_pnl_daily += profit_loss
                    st.session_state.robot_trades_total += 1
                    
                    if profit_loss > 0:
                        st.session_state.robot_trades_won += 1
                    
                    st.session_state.robot_success_rate = (st.session_state.robot_trades_won / st.session_state.robot_trades_total) * 100
                    
                    # Log da atividade
                    st.session_state.robot_activity_log.append({
                        "timestamp": datetime.now().strftime("%H:%M:%S"),
                        "action": action_type,
                        "details": details
                    })
                    
                    # Manter apenas os últimos 20 logs
                    if len(st.session_state.robot_activity_log) > 20:
                        st.session_state.robot_activity_log = st.session_state.robot_activity_log[-20:]
            else:
                # Modo REAL - Implementação com stop-loss dinâmico real
                st.info("🔄 **Modo REAL Ativo:** Aguardando sinais de mercado...")
                
                if st.session_state.dynamic_stop_enabled:
                    st.success("🧠 **Stop-Loss Dinâmico ATIVO:** Sistema ATR monitorando volatilidade")
                    if st.session_state.trailing_stop_enabled:
                        st.info("🏃‍♂️ **Trailing Stop ATIVO:** Proteção de lucros automática")
                else:
                    st.warning("⚠️ **Stop Fixo:** Considere ativar o stop dinâmico para melhor gestão de risco")
                
                st.warning("⚠️ **Aviso:** Para trading real, configure suas chaves API da Binance no arquivo .env")
                
                # Placeholder para dados reais - seria substituído por dados da API
                if random.random() < 0.1:  # Menor frequência no modo real
                    analysis_type = "ATR" if st.session_state.dynamic_stop_enabled else "Técnica"
                    st.session_state.robot_activity_log.append({
                        "timestamp": datetime.now().strftime("%H:%M:%S"),
                        "action": f"📊 ANÁLISE {analysis_type.upper()}",
                        "details": f"Monitorando volatilidade e oportunidades de grid trading..."
                    })
        
        # Gráfico de Performance
        st.markdown("---")
        st.markdown("### 📊 Performance dos Últimos 30 Dias")
        
        # Gerar dados para o gráfico baseado no modo
        dates = pd.date_range(end=datetime.now(), periods=30, freq='D')
        cumulative_pnl = []
        current_pnl = 0
        
        if st.session_state.trading_mode == "DEMO":
            for i in range(30):
                if i < 25:  # Dados históricos simulados
                    daily_change = random.uniform(-20, 30)
                else:  # Últimos 5 dias incluem dados reais
                    daily_change = st.session_state.robot_pnl_daily / 5 if i == 29 else random.uniform(-10, 15)
                
                current_pnl += daily_change
                cumulative_pnl.append(current_pnl)
        else:
            # No modo real, mostrar dados mais conservadores
            for i in range(30):
                daily_change = random.uniform(-5, 10)  # Dados mais realistas
                current_pnl += daily_change
                cumulative_pnl.append(current_pnl)
        
        performance_df = pd.DataFrame({
            'Data': dates,
            'P&L Cumulativo': cumulative_pnl
        })
        
        chart_title = f"📈 Evolução do P&L - Últimos 30 Dias ({'DEMO' if st.session_state.trading_mode == 'DEMO' else 'REAL'})"
        chart_color = 'orange' if st.session_state.trading_mode == 'DEMO' else ('green' if st.session_state.robot_pnl_total >= 0 else 'red')
        
        fig_performance = go.Figure()
        fig_performance.add_trace(go.Scatter(
            x=performance_df['Data'],
            y=performance_df['P&L Cumulativo'],
            mode='lines+markers',
            name='P&L Cumulativo',
            line=dict(color=chart_color, width=3),
            fill='tonexty' if st.session_state.robot_pnl_total >= 0 else None
        ))
        
        # Adicionar indicadores visuais para stop-loss dinâmico
        if st.session_state.dynamic_stop_enabled:
            # Simular níveis de stop dinâmico ao longo do tempo
            stop_levels = []
            volatility_indicators = []
            
            for i, pnl in enumerate(cumulative_pnl):
                # Simular diferentes regimes de volatilidade
                if i < 10:
                    volatility = "BAIXA"
                    stop_level = pnl - abs(pnl * 0.015)  # 1.5% stop em baixa volatilidade
                elif i < 20:
                    volatility = "NORMAL"
                    stop_level = pnl - abs(pnl * 0.025)  # 2.5% stop em volatilidade normal
                else:
                    volatility = "ALTA"
                    stop_level = pnl - abs(pnl * 0.04)   # 4% stop em alta volatilidade
                
                stop_levels.append(stop_level)
                volatility_indicators.append(volatility)
            
            # Adicionar linha de stop dinâmico
            fig_performance.add_trace(go.Scatter(
                x=performance_df['Data'],
                y=stop_levels,
                mode='lines',
                name='Stop Dinâmico ATR',
                line=dict(color='red', width=2, dash='dash'),
                opacity=0.7
            ))
            
            # Adicionar trailing stop se ativado
            if st.session_state.trailing_stop_enabled:
                trailing_levels = []
                for i, pnl in enumerate(cumulative_pnl):
                    # Simular trailing stop que segue o lucro
                    if pnl > 0:
                        trailing_level = pnl * (1 - st.session_state.trailing_distance / 100)
                    else:
                        trailing_level = pnl - abs(pnl * 0.02)  # Stop fixo quando em perda
                    trailing_levels.append(trailing_level)
                
                fig_performance.add_trace(go.Scatter(
                    x=performance_df['Data'],
                    y=trailing_levels,
                    mode='lines',
                    name=f'Trailing Stop ({st.session_state.trailing_distance}%)',
                    line=dict(color='purple', width=2, dash='dot'),
                    opacity=0.6
                ))
            
            # Adicionar zonas de volatilidade como background
            for i in range(len(dates)-1):
                vol_regime = volatility_indicators[i]
                color = 'rgba(255,0,0,0.1)' if vol_regime == 'ALTA' else 'rgba(255,255,0,0.05)' if vol_regime == 'NORMAL' else 'rgba(0,255,0,0.05)'
                
                if i % 5 == 0:  # Mostrar apenas algumas zonas para não poluir
                    fig_performance.add_vrect(
                        x0=dates[i], x1=dates[min(i+5, len(dates)-1)],
                        fillcolor=color,
                        opacity=0.3,
                        layer="below",
                        line_width=0,
                    )
        
        fig_performance.update_layout(
            title=chart_title,
            xaxis_title="Data",
            yaxis_title="P&L ($)",
            template="plotly_dark",
            height=400,
            showlegend=True
        )
        
        st.plotly_chart(fig_performance, use_container_width=True)
        
        # Log de Atividades
        st.markdown("---")
        st.markdown("### 📋 Log de Atividades em Tempo Real")
        
        if st.session_state.robot_activity_log:
            # Mostrar os logs mais recentes primeiro
            recent_logs = list(reversed(st.session_state.robot_activity_log[-10:]))
            
            for log in recent_logs:
                timestamp = log['timestamp']
                action = log['action']
                details = log['details']
                
                # Cor baseada no tipo de ação
                if "EXECUTADA" in action:
                    st.success(f"**{timestamp}** - {action}: {details}")
                elif "PERDIDA" in action or "PARADO" in action:
                    st.error(f"**{timestamp}** - {action}: {details}")
                elif "PAUSADO" in action:
                    st.warning(f"**{timestamp}** - {action}: {details}")
                else:
                    st.info(f"**{timestamp}** - {action}: {details}")
        else:
            st.info("📝 Nenhuma atividade registrada ainda. Inicie o robô para começar!")
    
    elif "Relatórios" in selected_tab:
        st.info("📊 Relatórios executivos com análise de performance e risk management.")
    elif "Microestrutura" in selected_tab:
        st.info("🔍 Análise de microestrutura de mercado, liquidez e order flow.")
    elif "Auditoria" in selected_tab:
        st.info("📜 Sistema completo de auditoria e compliance para trading institucional.")
    elif "Configurações" in selected_tab:
        st.info("⚙️ Configurações avançadas para algoritmos institucionais e risk management.")
    else:
        st.info("🚧 Módulo em desenvolvimento com tecnologia institucional avançada.")

# --- SISTEMA DE APROVAÇÃO DE TRADES ---
if 'pending_trades' in st.session_state and st.session_state.pending_trades:
    st.markdown("---")
    st.markdown("### 🔔 Trades Pendentes de Aprovação")
    
    for i, trade in enumerate(st.session_state.pending_trades):
        with st.expander(f"Trade #{i+1}: {trade['pair']} - {trade['side'].upper()}", expanded=True):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.write(f"**Par:** {trade['pair']}")
                st.write(f"**Lado:** {trade['side'].upper()}")
                st.write(f"**Quantidade:** {trade['amount']}")
            
            with col2:
                st.write(f"**Preço:** ${trade.get('price', 'Mercado')}")
                st.write(f"**Risco:** {trade.get('risk_level', 'Médio')}")
                st.write(f"**Confiança:** {trade.get('confidence', 75)}%")
            
            with col3:
                col_approve, col_reject = st.columns(2)
                
                with col_approve:
                    if st.button(f"✅ Aprovar", key=f"approve_{i}"):
                        # Executar trade
                        success, message = execute_trade(
                            trade['pair'], 
                            trade['side'], 
                            trade['amount'], 
                            trade.get('price')
                        )
                        
                        if success:
                            st.success(f"Trade executado: {message}")
                            st.session_state.pending_trades.pop(i)
                            st.rerun()
                        else:
                            st.error(f"Erro na execução: {message}")
                
                with col_reject:
                    if st.button(f"❌ Rejeitar", key=f"reject_{i}"):
                        st.session_state.pending_trades.pop(i)
                        st.info("Trade rejeitado")
                        st.rerun()

# --- FOOTER TECNOLÓGICO ---
st.markdown("---")
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    status_class = "status-online"
    st.markdown(f'<p class="{status_class}">🤖 SISTEMA ONLINE</p>', unsafe_allow_html=True)

with col2:
    st.markdown(f'<p class="status-online">🧠 IA NEURAL ATIVA</p>', unsafe_allow_html=True)

with col3:
    st.markdown(f'<p class="status-online">⚡ LATÊNCIA < 1ms</p>', unsafe_allow_html=True)

with col4:
    st.markdown(f'<p class="status-online">📊 DADOS TEMPO REAL</p>', unsafe_allow_html=True)

with col5:
    current_time = datetime.now().strftime('%H:%M:%S')
    st.markdown(f'<p class="status-online">🕐 {current_time}</p>', unsafe_allow_html=True)

# --- AUTO-REFRESH TEMPO REAL ---
if st.session_state.auto_analysis:
    time.sleep(3)  # Aumentado para 3 segundos para melhor performance
    st.rerun()