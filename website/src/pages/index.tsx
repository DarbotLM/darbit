import type {ReactNode} from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';
import CodeBlock from '@theme/CodeBlock';
import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';
import HomepageFeatures from '@site/src/components/HomepageFeatures';

import styles from './index.module.css';

const TASKS = [
  'Detect',
  'Segment',
  'Semantic',
  'Depth',
  'Classify',
  'Pose',
  'OBB',
];

function HomepageHeader() {
  return (
    <header className={clsx('hero', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className={styles.heroTitle}>
          Darbit
        </Heading>
        <p className={styles.heroSubtitle}>
          Detection Analysis Reasoning Bounded Interpolation Transformer
        </p>
        <p className={styles.heroTagline}>
          Real-time object detection, segmentation, pose, and OCR-ready text
          localization, plus training, export, and a local serving platform,
          in one Python package and CLI.
        </p>
        <div className={styles.buttons}>
          <Link className="button button--primary button--lg" to="/docs/overview">
            Get Started
          </Link>
          <Link
            className="button button--secondary button--lg"
            to="/docs/installation">
            Installation
          </Link>
          <Link
            className={clsx('button button--outline button--lg', styles.githubButton)}
            to="https://github.com/darbotlm/darbit">
            View on GitHub
          </Link>
        </div>
      </div>
    </header>
  );
}

function TaskStrip() {
  return (
    <section className={styles.taskStrip}>
      <div className="container">
        <p className={styles.taskStripLabel}>Seven vision tasks, one grammar</p>
        <div className={styles.taskBadges}>
          {TASKS.map((task) => (
            <span key={task} className={styles.taskBadge}>
              {task}
            </span>
          ))}
        </div>
      </div>
    </section>
  );
}

function QuickStart() {
  return (
    <section className={styles.quickStart}>
      <div className="container">
        <Heading as="h2" className={styles.sectionTitle}>
          Get started in two commands
        </Heading>
        <p className={styles.sectionSubtitle}>
          Install the package, then run inference with a pretrained checkpoint
          that downloads automatically on first use.
        </p>
        <Tabs groupId="quickstart-lang" queryString>
          <TabItem value="cli" label="CLI" default>
            <CodeBlock language="bash">
              {`pip install darbit\ndarbit predict model=yolo26n.pt source='https://darbit.example/assets/bus.jpg'`}
            </CodeBlock>
          </TabItem>
          <TabItem value="python" label="Python">
            <CodeBlock language="python">
              {`from darbit import YOLO\n\nmodel = YOLO("yolo26n.pt")\nresults = model("path/to/image.jpg")\nresults[0].show()`}
            </CodeBlock>
          </TabItem>
          <TabItem value="serve" label="Local Platform">
            <CodeBlock language="bash">
              {`pip install "darbit[solutions]"\ndarbit serve`}
            </CodeBlock>
          </TabItem>
        </Tabs>
      </div>
    </section>
  );
}

function CallToAction() {
  return (
    <section className={styles.cta}>
      <div className="container">
        <div className={styles.ctaCard}>
          <div>
            <Heading as="h2" className={styles.ctaTitle}>
              Read the docs, then ship
            </Heading>
            <p className={styles.ctaText}>
              Walk through installation, the CLI, every vision task, OCR text
              localization, the internal architecture, the local platform, and
              the Python API.
            </p>
          </div>
          <div className={styles.ctaButtons}>
            <Link className="button button--primary button--lg" to="/docs/overview">
              Read the Overview
            </Link>
            <Link className="button button--secondary button--lg" to="/docs/contributing">
              Contribute
            </Link>
          </div>
        </div>
      </div>
    </section>
  );
}

export default function Home(): ReactNode {
  return (
    <Layout
      title="Darbit — Real-time Vision, OCR, and a Local Platform"
      description="Darbit is a native, renamed and refactored YOLO-family computer vision package: object detection, segmentation, pose, depth, OCR-ready text localization, training, export, and a local darbit serve platform, in one Python package and CLI.">
      <HomepageHeader />
      <main>
        <TaskStrip />
        <QuickStart />
        <HomepageFeatures />
        <CallToAction />
      </main>
    </Layout>
  );
}
