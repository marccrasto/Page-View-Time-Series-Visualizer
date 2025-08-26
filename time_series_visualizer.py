import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')

# Clean data
df = df[(df['value'] >= df['value'].quantile(0.025)) & (df['value'] <= df['value'].quantile(0.975))]

def draw_line_plot():
    # Draw line plot
    fig, ax = plt.subplots(figsize=(14,4))
    ax.plot(df.index, df['value'])
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    


    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar = df.groupby([df.index.year, df.index.month]).agg(Average_Value=('value', 'mean'))
    df_bar.index.names = ['year', 'month']
    df_bar = df_bar.reset_index()
    df_bar = df_bar.sort_values(by=['year', 'month'])
    df_bar['month'] = pd.to_datetime(df_bar['month'], format='%m').dt.month_name()
    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    df_bar['month'] = pd.Categorical(df_bar['month'], categories=month_order, ordered=True)

    # Draw bar plot (pivot -> pandas bar)
    fig, ax = plt.subplots(figsize=(7, 6))

    df_pivot = df_bar.pivot(index='year', columns='month', values='Average_Value')
    df_pivot = df_pivot.reindex(columns=month_order)  # ensure Jan→Dec

    # Use the tab10 palette colors but via pandas/matplotlib
    colors = sns.color_palette('tab10', n_colors=12)
    df_pivot.plot(kind='bar', ax=ax, width=0.6, color=colors)
    
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')


    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig


def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Draw box plots (using Seaborn)
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    fig, axs = plt.subplots(1,2, figsize=(15,5), gridspec_kw={'width_ratios': [2, 2]})
    sns.boxplot(data=df_box, x='year', y='value', ax=axs[0], hue='year', width=0.8, palette='tab10', legend=False)
    sns.boxplot(data=df_box, x='month', y='value', ax=axs[1], hue='month', width=0.8, palette='tab10', legend=False, order=month_order)
    plt.tight_layout(pad=2.0)
    axs[0].set_xlabel('Year')
    axs[1].set_xlabel('Month')
    axs[0].set_title('Year-wise Box Plot (Trend)')
    axs[1].set_title('Month-wise Box Plot (Seasonality)')
    axs[0].set_ylabel('Page Views')
    axs[1].set_ylabel('Page Views')


    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig

draw_line_plot()
draw_bar_plot()
draw_box_plot()