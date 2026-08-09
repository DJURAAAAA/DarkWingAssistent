using System.Diagnostics;
using System.IO;
using System.Net;
using System.Net.Sockets;
using System.Security.Cryptography.X509Certificates;
using System.Text;
using System.Text.Json;
using System.Threading.Tasks;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Data;
using System.Windows.Documents;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Animation;
using System.Windows.Media.Imaging;
using System.Windows.Navigation;
using System.Windows.Shapes;
using System.Windows.Threading;
namespace DarkWingAssistant;

/// <summary>
/// Interaction logic for MainWindow.xaml
/// </summary>
public partial class MainWindow : Window
{

private TextBlock userText, botText;
    private DispatcherTimer? _timer;
    private int _secondsElapsed = 0;
    public MainWindow()
    {
        InitializeComponent();
        userText = new TextBlock();
        botText = new TextBlock();

    }
    private string userInput = "";
    private string botAnswer = "";
    private string messageTYPE = "";
    
    private void InitializeTimer()
    {
        // 1. Instantiate the timer
        _timer = new DispatcherTimer();

        // 2. Set the interval (e.g., tick every 1 second)
        _timer.Interval = TimeSpan.FromSeconds(1);

        // 3. Link the event handler that runs on every tick
        _timer.Tick += Timer_Tick;

        // 4. Start the timer
        _timer.Start();
    }

    private void Timer_Tick(object sender, EventArgs e)
    {
        _secondsElapsed++;

        
        if (_secondsElapsed >= 5)
        {
              
            botText.Visibility = Visibility.Visible;

            
            _timer.Stop();
        }

    }

    private async void TextButton_Click(object sender, RoutedEventArgs e)
    {
       
        if (GetUserReguest()){
            _secondsElapsed = 0;
            messageTYPE = "TXT";
            botAnswer = await connectionServer();
            InitializeTimer();


            AddMessage(userInput, true);

            AddMessage(botAnswer, false);
        }
    }

    private async void VoiceButton_Click(object sender, RoutedEventArgs e)
    {
        
        messageTYPE = "VC";
        string voiceText = await GetVoiceText();

        if (!string.IsNullOrWhiteSpace(voiceText))
        {
            userInput = voiceText;

            AddMessage(voiceText, true);

            botAnswer = await connectionServer();

            botText.Text = botAnswer;
            botText.Visibility = Visibility.Visible;
        }

    }
    private Border CreateBubble(string text, bool isUser)
    {
        TextBlock message = new TextBlock();

        message.Text = text;
        message.FontSize = 22;
        message.Foreground = Brushes.White;
        message.TextWrapping = TextWrapping.Wrap;


        Border bubble = new Border();

        bubble.Child = message;

        bubble.Padding = new Thickness(20);

        bubble.Margin = new Thickness(10);

        bubble.CornerRadius = new CornerRadius(20);


        if (isUser)
        {
            bubble.Background = Brushes.MediumPurple;
            bubble.HorizontalAlignment =
                HorizontalAlignment.Right;

            bubble.Width = 400;
        }
        else
        {
            bubble.Background =
                new SolidColorBrush(
                    Color.FromRgb(35, 35, 60)
                );

            bubble.HorizontalAlignment =
                HorizontalAlignment.Left;

            bubble.Width = 400;
        }


        return bubble;
    }
    private void AnimateBubble(UIElement element)
    {
        TranslateTransform transform =
            new TranslateTransform();


        element.RenderTransform = transform;


        DoubleAnimation move =
            new DoubleAnimation()
            {
                From = 40,
                To = 0,
                Duration =
                TimeSpan.FromMilliseconds(350)
            };


        DoubleAnimation fade =
            new DoubleAnimation()
            {
                From = 0,
                To = 1,
                Duration =
                TimeSpan.FromMilliseconds(350)
            };


        transform.BeginAnimation(
            TranslateTransform.YProperty,
            move);


        element.BeginAnimation(
            OpacityProperty,
            fade);
    }
    private void AddMessage(string text, bool user)
    {

        Border bubble = CreateBubble(text, user);


        ChatPanel.Children.Add(bubble);


        AnimateBubble(bubble);


        ChatScroll.ScrollToEnd();

    }
    private async void ShowMessage(TextBlock box)
    {
        box.Visibility = Visibility.Visible;

        TranslateTransform trans = new TranslateTransform();
        box.RenderTransform = trans;

        trans.Y = -50;

        DoubleAnimation animation = new DoubleAnimation()
        {
            From = -50,
            To = 0,
            Duration = TimeSpan.FromMilliseconds(400)
        };

        trans.BeginAnimation(
            TranslateTransform.YProperty,
            animation
        );
    }
    string SetMessageCorrection(string type, string message)
    {
        var messageDATA = new
        {
            Type = type,
            Message = message
        };

        return JsonSerializer.Serialize(messageDATA);
    }
    bool GetUserReguest()
    {
        userInput = InputBox.Text;
        if (string.IsNullOrWhiteSpace(userInput))
        {
            MessageBox.Show("Please enter your guestion first !");
            return false;
        }
        else
        {
            return true;
        }
    }
    public async Task<string> connectionServer()
    {
        IPAddress ipAddress = IPAddress.Parse("127.0.0.1");
        IPEndPoint remoteEndPoint = new IPEndPoint(ipAddress, 9000);
        using Socket client = new Socket(
    remoteEndPoint.AddressFamily,
    SocketType.Stream,
    ProtocolType.Tcp
);
        List<string> out_put = new List<string>();

        try
        {
            // 3. Connect asynchronously to the server
            await client.ConnectAsync(remoteEndPoint);
            Console.WriteLine("Connected to the server!");

            // 4. Format and transmit text payload as bytes
            string message = SetMessageCorrection(messageTYPE , userInput);
            byte[] messageBytes = Encoding.UTF8.GetBytes(message);
            await client.SendAsync(messageBytes, SocketFlags.None);

            // 5. Read incoming response payload into a buffer
            var buffer = new byte[1024];
            int bytesReceived = await client.ReceiveAsync(buffer, SocketFlags.None);
            string response = Encoding.UTF8.GetString(buffer, 0, bytesReceived);
            Console.WriteLine($"Server response: {response}");
            out_put.Add(response);
        }
        catch (SocketException ex)
        {
            Console.WriteLine($"Networking error occurred: {ex.Message}");
        }
        finally
        {
            // 6. Gracefully shut down the connection
            if (client.Connected)
            {
                client.Shutdown(SocketShutdown.Both);
            }
        }
        return out_put.Count > 0 ? out_put[0] : "No response";
    }
    public async Task<string> GetVoiceText()
    {
        var psi = new ProcessStartInfo
        {
            FileName = @"C:\Users\hp\Desktop\Jarvis\.venv\Scripts\python.exe",
            Arguments = @"C:\Users\hp\Desktop\Jarvis\listenBOT.py",

            RedirectStandardOutput = true,
            RedirectStandardError = true,

            UseShellExecute = false,
            CreateNoWindow = true
        };

        using var process = Process.Start(psi);

        if (process == null)
            return "";

        string output = await process.StandardOutput.ReadToEndAsync();
        string error = await process.StandardError.ReadToEndAsync();
        await process.WaitForExitAsync();

        return output.Trim();
    }
}