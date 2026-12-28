import HomeCallToAction from './home/HomeCallToAction';
import HomeFeatures from './home/HomeFeatures';
import HomeFooter from './home/HomeFooter';
import HomeHero from './home/HomeHero';
import HomeModules from './home/HomeModules';
import HomeNavigation from './home/HomeNavigation';
import HomeSteps from './home/HomeSteps';

export default function HomePage() {
  return (
    <main className="home">
      <HomeNavigation />
      <HomeHero />
      <HomeFeatures />
      <HomeModules />
      <HomeSteps />
      <HomeCallToAction />
      <HomeFooter />
    </main>
  );
}
